# Technical plan for Asynchronous video rendering

Dependencies: 001,003,006.

Use Postgres leases + LangGraph worker + trusted Manim templates + FFmpeg. Read docs/architecture and the existing contracts before editing.

1. Create local jobs migration with owner, unique key, lease, fencing token, attempts and status. Add enqueue, poll and cancel endpoints.

2. Implement trusted binary search template and isolated renderer with restricted resources, no secrets and no network. Validate MP4 and event times.

3. Generate optional local narration from approved text, merge, verify, upload privately and synchronize player by revision and event ID.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
