import unittest,json,subprocess
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout
import io
from scripts import loop
class Controller(unittest.TestCase):
    def flow(self,verdicts,**kw):
        i=iter(verdicts);self.calls=[]
        def mock(role,model,*args):
            self.calls.append((role,model))
            data=dict.fromkeys(loop.FIELDS,"sample")
            data["status"]=next(i)
            return data
        with redirect_stdout(io.StringIO()):
            return loop.run(loop.TASKS["000-T01"],{v:v for v in loop.POLICY['tiers']},mock,lambda *_:None,**kw)
    def test_escalation(self):
        self.assertEqual(self.flow(["READY","REVISE","READY","PASS"]),"PASS")
        self.assertEqual(self.calls,[("maker","light"),("checker","standard"),("maker","standard"),("checker","advanced")])
    def test_cap(self):
        self.assertEqual(self.flow(["READY","REVISE"]*3),"REVIEW_REQUIRED")
        self.assertEqual(len(self.calls),6)
    def test_block(self):
        self.assertEqual(self.flow(["BLOCKED"]),"BLOCKED")
        self.assertEqual(len(self.calls),1)
    def test_resume_checker(self):
        self.assertEqual(self.flow(["PASS"],role="checker",rnd=2),"PASS")
        self.assertEqual(self.calls,[("checker","strongest")])
    def test_no_self_approval(self):
        with self.assertRaises(ValueError):self.flow(["PASS"])
    def test_bad_blocker(self):
        d=dict.fromkeys(loop.FIELDS,"")
        d.update(status="BLOCKED",evidence="x")
        with self.assertRaises(ValueError):loop.validate(d,"maker")
    def test_model_selection(self):
        for t in loop.TASKS.values():
            for role in loop.ROLES:
                self.assertIn(loop.route(t,0,role),loop.POLICY["tiers"])
    def test_cli_contract(self):
        task=loop.TASKS["000-T01"]
        def stub(cmd,**opt):
            self.assertIn(b"000-T01",opt["input"])
            self.assertEqual(cmd[cmd.index("--model")+1],"model-id")
            s=json.loads(Path(cmd[cmd.index("--output-schema")+1]).read_text())
            status={"workspace-write":"READY","read-only":"PASS"}[cmd[cmd.index("--sandbox")+1]]
            self.assertIn(status,s["properties"]["status"]["enum"])
            data=dict.fromkeys(loop.FIELDS,"text")
            data["status"]=status
            Path(cmd[cmd.index("--output-last-message")+1]).write_text(json.dumps(data))
        with patch("scripts.loop.subprocess.run",side_effect=stub):
            for role in loop.ROLES:loop.validate(loop.invoke(role,"model-id",task,None),role)
    def test_cli_failure_stops(self):
        with patch("scripts.loop.subprocess.run",side_effect=subprocess.CalledProcessError(1,["codex"])):
            with self.assertRaises(subprocess.CalledProcessError):loop.invoke("maker","model",loop.TASKS["000-T01"],None)
