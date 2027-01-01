# Planned data boundaries
Supabase Auth supplies user IDs. Use local migrations and row-level ownership checks before any remote trial.
- conversations(id, owner_id, title), messages(id, conversation_id, client_message_id, role, text, source_ids, created_at). Unique conversation plus client message ID.
- lessons(id, owner_id, topic), lesson_revisions(id, lesson_id, parent_id, schema_version, spec_json, created_at). Revisions immutable. Never expose the private answer section to the browser.
- assessments(id, revision_id, step_id, prompt, grading_rule), attempts(id, assessment_id, owner_id, first_response, outcome, event_kind). Distinguish first attempts and replays. Aggregate progress by owner and concept.
- artifacts(id, revision_id, owner_id, kind, object_path, manifest, cache_key), render_jobs(id, owner_id, artifact_id, dedupe_key, status, lease_expires_at, fence, attempts, error_code). Unique owner and dedupe key. Authorize storage separately. Limit access to worker or owner as appropriate.
- Store private graph checkpoints using scoped thread IDs. Prune expired snapshots and video artifacts under an explicit retention policy.

Job transaction: atomically claim a pending or expired job with row locking and SKIP LOCKED, increment fence and attempt count, then commit. Render outside the transaction. Heartbeat and complete only with the same unexpired lease and fence. Stage objects by job and fence. A late worker cannot publish stale content. Retry delivery separately from rendering. Cap total rendering attempts at three. Test concurrent claims and recovery before a real workload.
