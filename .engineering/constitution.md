# WGI.AI engineering constitution

1. Build a new project. Existing experiments are references only. Keep one Python backend with a separate worker entry point. Isolate UI, data contracts and algorithms.
2. Default to offline fixtures. No billing activation, extra credits, paid fallbacks, required API keys for tests or unapproved live calls. Enforce a project quota before enabling a provider.
3. Every task references an approved requirement and a falsifiable acceptance check. Start with a red test when changing behavior. A maker cannot approve their own work. Approval belongs to the owner.
4. Compute transitions, grading and contrast checks in trusted code. Models may propose text and plans. Never execute generated Python, JS, shell or TeX. Constrain templates, files, time, memory, CPU and networking. No secrets or container socket in render jobs.
5. Use ownership checks, private artifacts, strict inputs and redacted logs. Never load local secrets into Codex context. No live database writes, publishing, dependency changes beyond scope or participant activity without authorization.
6. Verify the original lesson is unchanged after a fork. Use revision and event IDs across representations. Fail back to verified explanation if no contrast can be proven.
7. Never invent tests, sources or study outcomes. A technically correct render does not prove learning. Include failure cases and denominators.
8. Changes to protected specifications, policies or research protocol require explicit owner review before implementation.
