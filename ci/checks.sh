#!/usr/bin/env bash
set -euo pipefail

python -m ruff check --select E9,F63,F7,F82 apps packages scripts tests ci
python ci/check_contracts.py

# The local baseline skips API or demo tests when their dependencies are absent.
python -c 'import fastapi, httpx, pydantic'
node --version
python scripts/verify.py

npm --prefix apps/web run check
npm --prefix apps/web test
