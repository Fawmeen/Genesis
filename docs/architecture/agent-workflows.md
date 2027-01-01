# Proposed runtime graphs
- Research: route by user need, check cache, optionally search, deduplicate and index sources, then generate cited text. Map source IDs to actual retrieved URLs. Label missing evidence.
- Lesson: model proposes an objective, approved type and explanation. Validate and compute actual steps with the oracle. Allow one structured repair and fall back to supported text. Local mode has no model.
- Widget: whitelist component, validate configuration, verify transitions, present checkpoint, grade server-side, propose and verify contrast, restore parent, then transfer.
- Manim: check exact artifact identity, plan scenes, validate template data, render, inspect timing and frames, optionally narrate, merge and verify, publish the selected output. Catch deterministic input failures early. Retry transient operations only with a cap. Retain a verified silent video if speech fails and label it. Return the merged artifact after successful narration.
- Checkpoint long workflows durably. Every side effect must be safe to retry. A graph checkpoint alone does not provide exactly-once storage or job scheduling.

The development role loop never processes learner prompts. See https://docs.langchain.com/oss/python/langgraph/persistence and https://docs.manim.community/en/stable/installation/docker.html for integration reference.
