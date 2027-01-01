# Technical plan for Conversation persistence

Dependencies: 001.

Use FastAPI + PostgreSQL + Next.js. Read docs/architecture and the existing contracts before editing.

1. Create local migration and repository with stable cursor and idempotent client message IDs.

2. Add owner-scoped list, rename and deletion operations with confirmation in the UI.

3. Handle interrupted streams and safe continuation by request ID.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
