# Setup audit for 000-T01

**Maker review log · 2027-01-01 · FR1 / AC1**

The offline verifier exited 0. Of 21 Python tests, **15 passed and 6 skipped**. All skips were API tests. **4 of 4** demo paths passed with a simulated DOM. No application files changed.

## Scope and checkout

`tasks.json` assigns the setup audit to `000-T01`. In `specs/000-foundation/status.json`, the current task is `000-T01`, the feature is `PLANNED` and its dependency list is empty. This review covers only AC1 in `specs/000-foundation/acceptance.md`. Integration and CI belong to later tasks.

Run the commands below in Windows PowerShell from the inner `wgi-ai` directory. On branch `feature/foundation`, `git rev-parse --short HEAD` returned `42e4a83`. The audit already existed as an untracked file at the start of this run.

| Component | Inspected paths |
| --- | --- |
| Offline lesson and Next.js client | `demo/index.html`, `apps/web/app/page.tsx` |
| Local practice API and contracts | `apps/api/main.py`, `packages/contracts/lesson.schema.json`, `docs/architecture/api-contracts.md` |
| Binary search and contrast validation | `packages/learning_engine/binary.py` |
| Storyboard and worker | `packages/visualization_engine/scene.py`, `apps/worker/main.py` |

## Observed environment

| PowerShell command | Observed |
| --- | --- |
| `[System.Environment]::OSVersion.VersionString` | Microsoft Windows NT 10.0.26300.0 |
| `$PSVersionTable.PSVersion.ToString()` | 5.1.26100.9818 |
| `python --version` | Python 3.12.4 |
| `node --version` | v20.19.6 |
| `npm.cmd --version` | 10.8.2 |
| `git --version` | git version 2.46.0.windows.1 |

`Get-Command git,python,py,node,npm.cmd` resolved Python to `$env:LOCALAPPDATA\Programs\Python\Python312\python.exe` and Node to `$env:ProgramFiles\nodejs\node.exe`. Node is below the 22.14+ recommendation in `START_HERE.md`. It ran the standalone demo checks.

In the Maker sandbox, `py -3.12 --version` exited 112 with `No installed Python found!`. The same version probe outside the sandbox returned `Python 3.12.4`. Use `python` in the sandbox after confirming its version above. All lesson checks ran inside the sandbox.

## Offline baseline and review log

Run the baseline from the repository root with bytecode writes disabled.

```powershell
$env:PYTHONDONTWRITEBYTECODE = '1'
python scripts/verify.py
```

The command exited 0 with this summary.

```text
12 specs, 36 synchronized tasks, no dependency cycles.
Ran 21 tests in 0.490s
OK (skipped=6)
Four lesson paths passed using a DOM double.
```

The verifier checks required spec files, task and acceptance text, and dependency cycles. It runs `python -B -m unittest discover -s tests -v` followed by `node tests/e2e/demo.cjs` when Node is available and the Python suite succeeds.

| Path | Result |
| --- | --- |
| `tests/test_binary.py` | 5 passed |
| `tests/test_handoff.py` | 1 passed |
| `tests/test_loop.py` | 9 passed |
| `tests/integration/test_api.py` | 6 skipped with `Install requirements.txt to run the local API tests` |
| `tests/e2e/demo.cjs` | 4 paths passed using a DOM double |

The demo exercises both first answers and both transfer answers on a fixed fixture. The handoff and controller tests simulate model calls. No provider was contacted.

### Additional offline checks

Each command in this section exited 0. The first two repeat checks included in the baseline counts.

| Command | Observed output |
| --- | --- |
| `node tests/e2e/demo.cjs` | `Four lesson paths passed using a DOM double.` |
| `python -B -m unittest discover -s tests -p test_binary.py -v` | `Ran 5 tests in 0.350s` and `OK` |
| `python -B -m apps.worker.main` | JSON with `dry_run: true`. Scene `s0` highlights index 3 in [0, 6] and goes right. Scene `s1` highlights index 5 in [4, 6] and reports found. No video was rendered. |

The following check printed `Target 8 goes left. Target 23 and storyboard still go right, then find index 5.`

```powershell
@'
from packages.learning_engine.binary import contrast, trace
from packages.visualization_engine.scene import storyboard

a = [2, 5, 8, 12, 16, 23, 38]
original = trace(a, 23)
assert [s.public() for s in original] == [
    dict(index=0, lo=0, hi=6, mid=3), dict(index=1, lo=4, hi=6, mid=5)]
assert [s.expected for s in original] == ["right", "found"]
alt = contrast(a, 23, 0, "left")
assert alt == dict(target=8, choice="left", step=original[0].public())
assert trace(a, alt["target"])[0].expected == "left"
assert a == [2, 5, 8, 12, 16, 23, 38] and trace(a, 23) == original
assert [(s["highlight"], s["transition"]) for s in storyboard(a, 23)] == [(3, "right"), (5, "found")]
print("Target 8 goes left. Target 23 and storyboard still go right, then find index 5.")
'@ | python -B -
```

The following local assertion check reproduced the duplicate-midpoint case. It exited 0 and printed `Invalid duplicate-midpoint contrast suppressed; original trace unchanged.`

```powershell
@'
from packages.learning_engine.binary import contrast, trace

values = [2, 2, 4]
target = 4
original = trace(values, target)
assert [(step.mid, step.expected) for step in original] == [(1, 'right'), (2, 'found')]
assert contrast(values, target, 0, 'left') is None
assert values == [2, 2, 4]
assert trace(values, target) == original
print('Invalid duplicate-midpoint contrast suppressed; original trace unchanged.')
'@ | python -B -
```

## Dependency inventory

These probes use the same interpreter as the baseline. All three `Test-Path` calls returned `False`. Python reported optimization level 0, so assertions ran.

```powershell
Test-Path -LiteralPath .venv/Scripts/python.exe
Test-Path -LiteralPath apps/web/node_modules
Test-Path -LiteralPath apps/web/package-lock.json
@'
import sys
from importlib import metadata, util
print(sys.executable)
print("Optimization", sys.flags.optimize)
for name in ("fastapi", "uvicorn", "httpx", "pydantic", "pytest", "langgraph"):
    try:
        version = metadata.version(name)
    except metadata.PackageNotFoundError:
        version = "missing"
    print(name, version, "importable:", util.find_spec(name) is not None)
'@ | python -B -
```

| Package | Declaration | Required version | Observed |
| --- | --- | --- | --- |
| `fastapi` | `requirements.txt` | `==0.141.1` | Missing. All six API integration tests skipped. |
| `uvicorn` | `requirements.txt` | `==0.52.1` | Missing. Needed to start the local API. |
| `httpx` | `requirements.txt` | `==0.28.1` | `0.27.2` installed, below the pin. |
| `pydantic` | `requirements.txt` | `==2.13.4` | `2.8.2` installed, below the pin. |
| `pytest` | `requirements-dev.txt` | `>=8,<10` | Missing. The baseline uses standard-library `unittest`. |
| `langgraph` | `apps/api/requirements-graph.txt` | `>=1,<2` | Missing. Used by the optional graph exercise. |

The API test guard requires discoverable `fastapi`, `httpx` and `pydantic` modules. Only `fastapi` was absent among those three. The test runner skipped health, public step, wrong choice, replay, absent target and invalid input coverage.

`apps/web/package.json` declares Next.js, React, React DOM, TypeScript, type definitions, Vitest and Playwright. The app has no local `node_modules` or npm lockfile. No packages were installed during this audit.

## Remaining risk and next action

The API and web app were not started. Missing dependencies left the API tests, optional graph exercise, web typecheck (`npm run check`), Vitest suite (`npm test`), production build (`npm run build`) and browser flow (`npm run e2e`) unverified. The test in `apps/web/e2e/lesson.pw.ts` needs both services and Chromium to verify the contrast and restoration of the original target in a browser. CI was outside this task.

### Earlier evidence and temporary files

The pre-existing audit recorded two successful verifier runs (0.412s and 0.464s for 21 tests, six skips, four demo paths) and a five-test binary run (0.333s). It also recorded a previous Checker run with 12 passes, six skips and three errors in the temporary-directory tests. That run exited 1 before Node ran, and the reported retry outside the sandbox failed.

The handoff and controller tests need writable temporary storage. In this Maker session, `python -B -c "import sys, tempfile; print(sys.version.split()[0], tempfile.gettempdir())"` printed `3.12.4` and the local Windows Temp path. All ten handoff and controller tests passed. A separate read-only session may have different temporary storage permissions.

### Independent Checker handoff

1. Open a fresh read-only session at the same repository root. Read `AGENTS.md`, `.engineering/checker.md` and `specs/000-foundation/`. Review only `000-T01` against FR1 and AC1.
2. Run `git status --short --untracked-files=all` and `git diff --exit-code HEAD --`. The Maker observed only `?? docs/setup-audit.md` and an empty tracked diff (exit 0). Open the untracked audit directly. Git diff omits it.
3. Reproduce the offline baseline and dependency probes above. Check one independent edge case. If temporary storage fails, report the error and run `node tests/e2e/demo.cjs` separately to retain the demo evidence. A partial run leaves the baseline unverified in that session.
4. Report PASS, REVISE or BLOCKED with observed evidence to the owner. No installs, keys or network access are needed for this audit. Owner acceptance and any later integration work remain separate decisions.
