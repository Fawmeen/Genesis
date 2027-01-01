# Technical plan for Lesson specification and algorithm traces

Dependencies: 000.

Use Python oracle + JSON Schema + Pydantic. Read docs/architecture and the existing contracts before editing.

1. Extend the practice request into a typed internal LessonSpec with immutable revision, inputs, step IDs and objective. Add public views.

2. Test inclusive bounds, lower midpoint, duplicate match-any, equality, empty input rejection and absent targets. Retain the existing oracle.

3. Add contract fixtures and generated TypeScript representations for allowed event types.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
