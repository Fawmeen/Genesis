# Technical plan for LangGraph orchestration

Dependencies: 005.

Use LangGraph + typed FastAPI graph state. Read docs/architecture and the existing contracts before editing.

1. Extend the optional graph into a typed router for text, research, widget and video requests. Provide fixture adapters.

2. Create local-first provider interface with explicit free-only opt-in, call budget, timeout and one repair for bad output.

3. Expose versioned progress, answer and failure events. Persist resumable jobs by thread identifier when configured.

Start each task with a reproducible failing check or documented baseline. Keep the previous path available until the replacement passes. Roll back with a reviewed Git change and a tested local migration reversal when applicable.
