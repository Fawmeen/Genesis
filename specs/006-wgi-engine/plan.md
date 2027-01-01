# Technical plan for Interactive visualization engine

Dependencies: 005.

Use Next.js + TypeScript widget registry. Read docs/architecture and the existing contracts before editing.

1. Extract the existing board into a registered widget and add step, back, reset and guided playback with prediction pauses.

2. Bind edited inputs to a new revision and preserve the previous lesson for comparison. Prevent stale responses.

3. Add keyboard labels, status announcements, reduced motion and narrow-screen tests.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
