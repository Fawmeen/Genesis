# Technical plan for Verified counterfactual feedback

Dependencies: 008.

Use Verified trace comparison + deterministic contrast search. Read docs/architecture and the existing contracts before editing.

1. Extend the existing one-input contrast to verified candidate selection, with immutable before state and policy metadata.

2. Add explicit no-valid-example fallback and compare results against the independent oracle across boundaries.

3. Add separate BFS and FIFO adapters, fixtures and UI. Fix BFS discovery at enqueue and FIFO eviction at oldest insertion. Document allowed changes.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
