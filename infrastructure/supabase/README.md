# Local migration plan
No live schema changes are included. Implement specs 001, 002, 007 and 008 against a local database first. Include policies, owner-denial tests and rollback for each migration. Never store service-role credentials in the frontend. See docs/architecture/database.md.
