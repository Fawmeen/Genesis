# Technical plan for Foundation and reproducible setup

Dependencies: none.

Use Git + Python + Node. Read docs/architecture and the existing contracts before editing.

1. Create docs/setup-audit.md. Inspect the actual checkout, run the offline checks and record environment, commands, gaps and evidence. Documentation only.

2. Install permitted dependencies locally if approved. Validate API, typecheck, vitest, production build and browser flow. Capture lockfile and reproducible commands.

   Apply these principles when 000-T02 requires a code or configuration change. Keep the API, learning engine, worker and web UI responsible for their existing concerns. Use small interfaces at their boundaries and depend on the existing contracts rather than duplicating lesson rules. Prefer the smallest clear change that satisfies AC2, with explicit input validation and visible failure handling. In the frontend, preserve semantic controls, keyboard access, readable status and loading states, and the original lesson state after showing a contrast. For any generative AI related path, use offline fixtures and deterministic verification, keep generated content outside trusted grading and execution, and require explicit quota controlled opt-in before a provider call. Avoid adding abstractions or features that 000-T02 does not need.

3. Add CI for lint, contracts and tests with dummy credentials and no live model calls.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
