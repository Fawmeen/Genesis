# Spec-driven workflow
The planner proposes a scoped change. The owner reviews it. The maker implements one task. The checker uses a fresh read-only session. The owner accepts the change after evidence review. The runtime LangGraph agents have no part in this development loop.

## Operating rules
1. Choose the next ready task in specs/README.md. Validate prerequisites manually. Drafts are PLANNED until reviewed. Update the feature's status.json as owner to track IN_PROGRESS, BLOCKED, VERIFIED or ACCEPTED, accepted_tasks and current_task. Commit governance updates before running the controller. Approving RUN confirms review for the selected task. Dependencies are displayed, not enforced.
2. Run python scripts/loop.py ID for a cost-free preview. Add --run only for real Codex usage. Difficulty is preclassified per task in tasks.json. model-routing.yaml uses the JSON subset of YAML to keep the runner dependency-free. Each REVISE raises both model tiers by one until strongest. Critical tasks begin at strongest. All tasks need human review. There is no model discovery, automatic spending switch or guarantee that an account offers four different models.
3. The CLI runs codex exec with a model argument, workspace-write for Maker and read-only for Checker, a JSON output schema and a 30-minute timeout per invocation. Stop on transport errors or malformed results. A normal uninterrupted run uses at most six invocations. Re-running blocked roles uses extra allowance. Check account and file changes before resuming.
4. READY goes to review. REVISE goes to correction. BLOCKED prints the required handoff. PASS means the checker recommends acceptance. REVIEW_REQUIRED leaves the task to the owner. Evidence and status live privately in .runs/ID/events.jsonl and .runs/ID/status.json. Rounds in the log are zero-based. A stale or mismatched commit prevents automatic resumption. Review before re-running an interrupted role, since work may already be present.
5. Do not run two tasks concurrently in one checkout. Use a trusted fresh branch without secrets. Protected-file detection checks Git status after calls. It is not a security boundary. The controller cannot prove that model-reported evidence is true. Inspect untracked files and independently run the relevant tests. No automatic merging or rollback.

## Manual review prompt
Open a fresh read-only Codex session. Ask: Read AGENTS.md and .engineering/checker.md. Review only task 000-T01 against specs/000-foundation, including new files in git status. Reproduce the stated checks. Return PASS, REVISE or BLOCKED with observed evidence. Do not edit anything.

Official references: https://developers.openai.com/codex/guides/agents-md/ and https://developers.openai.com/codex/cli/reference/
