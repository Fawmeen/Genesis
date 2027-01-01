# Human intervention
Complete independent work first. Use BLOCKED only for a specific external need. Supply all fields. Never ask for a key, token or password in chat. Ask the owner to configure the value locally.
- question: What decision or action is needed?
- reason: What task or safety check depends on it?
- steps: Exact local actions, operating system and paths.
- alternative: An offline option or an explicit description of why none exists.
- verify: A safe, non-secret command and expected result.
- evidence: What was inspected, run and still needs validation?

Example: Browser tests require Chromium. In apps/web, after reviewing npm dependencies, run npx playwright install chromium. Alternatively run tests on an existing approved machine. Verify npm run e2e with both services up. Keep the task blocked until the required test passes. Rerun with --resume to recheck the prerequisite.
