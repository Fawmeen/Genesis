# Current practice API
Bind to loopback only. Run uvicorn and open /docs for the generated contract. These are deliberately stateless, unauthenticated development routes.

| Route | Input | Response |
|---|---|---|
| GET /health | none | ok and mode |
| POST /v1/step | values, target, optional zero-based index | index, lo, hi, mid |
| POST /v1/checkpoint | same input as /v1/step | revision_id, step_id, objective, inputs (values and target), index, lo, hi, mid |
| POST /v1/predict | same fields plus choice left/right/found and optional mode contrast/replay | correct, expected, contrast or null, finished, absent |

Invalid shape, unsorted array, unknown decision or impossible index returns 422. For target 23 with [2,5,8,12,16,23,38], index 0 and choice left, expected is right and contrast.target is 8. For index 1 choice found, finished is true.

## Planned routes
POST /v1/lessons for a new revision, POST /v1/lessons/{id}/fork for parameter changes, POST /v1/checkpoints/{id}/attempts for server scoring, POST /v1/videos for a 202 job ID, GET /v1/jobs/{id} for owner-only status and short-lived playback links, DELETE /v1/jobs/{id} for cancellation. Include idempotency keys for mutations. Use 401 for missing identity, 404 for inaccessible resources, 409 for stale revision or lease, 422 for invalid values and 429 for quota limits. These routes are design targets only.
