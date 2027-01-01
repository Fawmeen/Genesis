# First session on Windows
Extract the ZIP. Open the inner wgi-ai directory in VS Code. Use PowerShell in that directory. Do not copy files into the old project.

## 1. Try it without an account
Double-click demo/index.html. Pick Left on the first interval, compare the new target, then try the transfer question. This example has two choices and a fixed fixture. The API version also supports Found, edited arrays, backtracking and absent targets.

## 2. Verify the starter
Use Git and Python 3.12. Node 22.14+ is recommended for the web tooling. Replace py with python3 on Linux/macOS. The first two commands work without pip packages. API tests skip if dependencies are absent, and Node checks skip if Node is missing.

    py -3.12 scripts/verify.py
    py -3.12 scripts/loop.py 000-T01

The second command is a preview. It cannot call a model or edit a file.

## 3. Start the local API
Use a private virtual environment. Installing packages requires internet access. No provider key is needed. No PowerShell execution policy change is required.

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
    .\.venv\Scripts\python.exe scripts/verify.py
    .\.venv\Scripts\python.exe -m uvicorn apps.api.main:app --host 127.0.0.1 --port 8000

Open http://127.0.0.1:8000/docs. Check GET /health. Try POST /v1/step with {"values":[2,5,8,12,16,23,38],"target":23}. Expect midpoint index 3. If npm is unavailable you can still exercise the API here.
On Linux/macOS use python3 -m venv .venv and .venv/bin/python in place of the Windows executable.

## 4. Start the browser application
In another terminal from the root:

    cd apps/web
    npm install
    npm run dev

Open http://127.0.0.1:3000. Select Start lesson, Go left, Continue original search, Found it. For optional browser verification run these commands in a third terminal in apps/web, while both servers are running:

    npm run check
    npm test
    npx playwright install chromium
    npm run e2e

Stop dev with Ctrl+C before npm run build. Review and commit the generated package-lock.json for reproducibility. The starter does not include a fabricated lockfile. If an environment blocks package registries, use the offline demo until you have access.

## 5. Optional graph and storyboard exercises
From the root:

    .\.venv\Scripts\python.exe -m pip install -r apps/api/requirements-graph.txt
    .\.venv\Scripts\python.exe -m apps.api.graph
    py -3.12 -m apps.worker.main

The graph exercise is separate from the practice endpoint. The worker prints a JSON storyboard. It does not create a video.

## 6. Prepare the new repository
Do this only in the extracted directory, separate from any other Git project. Review git status for private files. No GitHub remote is needed. If Git needs identity, configure your preferred name and email locally.

    git init -b main
    git add .
    git status --short
    git commit -m "Initialize WGI.AI specifications and local practice starter"
    git switch -c feature/foundation

If you already initialized this project, skip git init. Never commit keys. Keep the working tree clean before a fresh controller task.

## 7. Choose how to use Codex
Interactive use has no Python controller prerequisite. Open the root in Codex and paste docs/FIRST_PROMPT.md. For manual maker/checker review use separate conversations as described in .engineering/workflow.md.

For automatic routing, use an approved Codex CLI installation signed in via ChatGPT. Review https://developers.openai.com/codex/noninteractive/ and your account's remaining allowance. Confirm custom providers and extra paid usage are disabled. The script cannot see billing or guarantee service availability. Do not proceed with live calls if you cannot confirm your budget.

    codex --version
    codex login status
    codex exec --help
    py -3.12 scripts/loop.py 000-T01 --run

Check /model in interactive Codex for valid model IDs. Enter IDs when asked. Repeating a single ID across tiers is allowed. You can also copy .engineering/models.example.json to .engineering/models.local.json and edit the latter. These names are never API keys. Type RUN to approve this one task. Inspect output, git status and new files. No automatic commit or publish occurs.

If blocked, follow the displayed local steps, verify and resume in the same checkout and commit:

    py -3.12 scripts/loop.py 000-T01 --run --resume

The program starts the interrupted role in a new session. Do not use --resume with unrelated changes. For an interrupted external process check that it has stopped before retrying. After PASS inspect all changes, update the relevant task checkbox and status.json, and make your own reviewed commit before the next task. For REVISE the controller passes feedback automatically for up to three rounds. For REVIEW_REQUIRED inspect the log and correct the problem manually before a new baseline. If the model or CLI cannot be used, continue in interactive mode. Do not disable the sandbox.

Optional alternative API only: with Docker installed, use docker compose up --build api from the root instead of the local Uvicorn command. It requires fetching the Python image and packages. This Compose file does not launch a database or a Manim sandbox.
