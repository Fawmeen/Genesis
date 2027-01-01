# Technical plan for Learning evaluation and reliability

Dependencies: 007,009,010.

Use Controlled comparison + local export. Read docs/architecture and the existing contracts before editing.

1. Implement fixed assignment per anonymous participant and equivalent prompts, time limits and transfer items in each arm.

2. Implement export validation, per-person accuracy, group means, percentage-point gap, uncertainty and missing-data report.

3. Add benchmark for event mismatch, generation latency, repair rate, cache hits and provider calls. Write demo protocol.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
