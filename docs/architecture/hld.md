# Target system
A modular Python application with separate web and rendering processes. Next.js controls presentation. FastAPI controls identity, lesson creation, public data and requests. PostgreSQL persists job leases and revision ownership. Render work continues independently of the browser.
```mermaid
flowchart TD
  U[Learner] <--> N[Next.js]
  N <-->|REST and answer stream| F[FastAPI]
  F --> G[LangGraph learning workflow]
  G <-->|optional| P[Free model and search adapters]
  G --> L[Validated LessonSpec]
  L --> W[Interactive widget and assessment]
  W --> N
  W --> C[Verified contrast]
  C --> W
  F <-->|Auth and history| S[(Supabase)]
  L -->|video request| Q[(Postgres jobs)]
  Q <--> R[Python Manim worker]
  R --> V[Private MP4 and timing manifest]
  V -->|Authorized playback| N
```
The starter implements one local practice path. The graph example and storyboard are separate runnable exercises. External integration is future work in the specs. The Codex controller is a development tool only.
