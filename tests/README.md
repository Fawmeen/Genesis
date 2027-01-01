# Verification
- python scripts/verify.py runs offline Python unittest discovery, checks spec/task agreement and detects dependency cycles. It uses Node for the offline two-question event paths if available. The DOM double is not browser testing.
- python -m pytest tests after installing dev requirements is an alternative. API tests use FastAPI TestClient, not remote endpoints. Provider and controller responses are simulated.
- Run npm run check, npm test, npm run build and npm run e2e in apps/web per START_HERE.md. Browser tests require both services and installed Chromium.
- Before enabling real deployment, add a two-user authorization test, an interrupted render, stale worker fencing, a signed link expiration, wrong source IDs, a no-network sandbox check and final MP4 frame-to-step comparison.
