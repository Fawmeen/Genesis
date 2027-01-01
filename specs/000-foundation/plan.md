# Technical plan for Foundation and reproducible setup

Dependencies: none.

Use Git + Python + Node. Read docs/architecture and the existing contracts before editing.

1. Create docs/setup-audit.md. Inspect the actual checkout, run the offline checks and record environment, commands, gaps and evidence. Documentation only.

2. Install permitted dependencies locally if approved. Validate API, typecheck, vitest, production build and browser flow. Capture lockfile and reproducible commands.

3. Add CI for lint, contracts and tests with dummy credentials and no live model calls.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
