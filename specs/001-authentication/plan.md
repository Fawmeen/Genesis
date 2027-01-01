# Technical plan for User identity and ownership

Dependencies: 000.

Use Supabase Auth + PostgreSQL. Read docs/architecture and the existing contracts before editing.

1. Implement a token verifier with configured issuer, audience and signature validation. Make local demo mode explicit.

2. Write local owner policies and repository tests for two users. No remote migrations.

3. Add a sign-in screen and clear personal caches on logout.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
