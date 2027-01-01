# Technical plan for Learning progress

Dependencies: 002,008.

Use Owner-scoped aggregates + rules. Read docs/architecture and the existing contracts before editing.

1. Aggregate by user, concept and version with eligible first attempts only.

2. Introduce a configurable threshold and show the supporting counts and prerequisite link.

3. Implement owner-confirmed reset of progress including derived aggregates with retention documented.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
