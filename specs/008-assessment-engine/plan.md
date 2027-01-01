# Technical plan for Prediction and transfer

Dependencies: 001,006.

Use Server-side scorer + attempts + event log. Read docs/architecture and the existing contracts before editing.

1. Store canonical state server-side, issue a checkpoint token and return only visible data. Remove practice shortcuts in study mode.

2. Record first answer, outcome, step ID, topic and revision. Permit replay with a distinct event type.

3. Generate unseen balanced test items with left, right, match and eventual absence cases. Separate these from worked examples.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
