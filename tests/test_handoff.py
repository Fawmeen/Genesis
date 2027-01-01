"""Simulated blocked checker followed by a checker-only resume. No model or Git changes."""
import contextlib,io,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from scripts import loop

class Handoff(unittest.TestCase):
    def test_block_and_resume(self):
        task=loop.TASKS["000-T01"]
        with tempfile.TemporaryDirectory() as d:
            root=Path(d).resolve()
            folder=root/task["spec"]
            folder.mkdir(parents=True)
            (folder/"status.json").write_text('{"dependencies":[]}')
            def git(*args):
                return str(root) if "--show-toplevel" in args else "abc" if "HEAD" in args else ""
            roles=[]
            def fake(role,*args):
                roles.append(role)
                result=dict.fromkeys(loop.FIELDS,"local step")
                result["status"]=["READY","BLOCKED","PASS"][len(roles)-1]
                return result
            login=loop.subprocess.CompletedProcess([],0,b"",b"Logged in using ChatGPT")
            argv=["loop.py","000-T01","--run"]
            with (patch.object(loop,"ROOT",root),patch.object(loop,"git",git),
                  patch.object(loop,"invoke",fake),patch.object(loop,"get_models",return_value=dict.fromkeys(loop.POLICY["tiers"],"test")),
                  patch("scripts.loop.shutil.which",return_value="test"),patch("scripts.loop.subprocess.run",return_value=login),
                  patch.dict("os.environ",{"OPENAI_API_KEY":"","CODEX_API_KEY":"","OPENAI_BASE_URL":""}),
                  patch("builtins.input",return_value="RUN"),contextlib.redirect_stdout(io.StringIO())):
                with patch("sys.argv",argv):self.assertEqual(loop.main(),2)
                state=root/".runs"/"000-T01"/"status.json"
                self.assertEqual(json.loads(state.read_text())["status"],"BLOCKED")
                with patch("sys.argv",argv+["--resume"]):self.assertEqual(loop.main(),0)
                self.assertEqual(roles,["maker","checker","checker"])
                self.assertEqual(json.loads(state.read_text())["status"],"PASS")
