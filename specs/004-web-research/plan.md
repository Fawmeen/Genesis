# Technical plan for Source-grounded research

Dependencies: 003.

Use Optional Tavily adapter + source registry. Read docs/architecture and the existing contracts before editing.

1. Add explicit search control, quota check, opt-in adapter and stub responses.

2. Resolve citation IDs against the current retrieval result. Only allow safe HTTP or HTTPS links and treat results as data.

3. Show source titles, links and retrieval time. Label a failed retrieval and avoid unsupported current claims.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
