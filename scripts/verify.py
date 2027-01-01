"""Credential-free checks. Fails if a baseline contract, dependency edge or test breaks."""
from pathlib import Path
import subprocess,sys,json,shutil
root=Path(__file__).resolve().parents[1]
def main():
    items=json.loads((root/"tasks.json").read_text(encoding="utf-8"))
    assert len(items)==len({i["id"] for i in items})==36
    deps={}
    for t in items:
        path=root/t["spec"]
        for name in ("spec.md","plan.md","acceptance.md","tasks.md","status.json"):
            assert (path/name).is_file(),name
        assert t["acceptance"] in (path/"acceptance.md").read_text(encoding="utf-8")
        assert t["task"] in (path/"tasks.md").read_text(encoding="utf-8")
        deps[path.name[:3]]=json.loads((path/"status.json").read_text(encoding="utf-8"))["dependencies"]
    def visit(key,stack):
        assert key not in stack,stack
        for dep in deps[key]:visit(dep,stack+[key])
    for key in deps:visit(key,[])
    print("12 specs, 36 synchronized tasks, no dependency cycles.",flush=True)
    subprocess.run([sys.executable,"-B","-m","unittest","discover","-s","tests","-v"],cwd=root,check=True)
    if shutil.which("node"):subprocess.run(["node","tests/e2e/demo.cjs"],cwd=root,check=True)
    else:print("SKIP: Node.js unavailable, demo events not checked.")
if __name__=="__main__":main()
