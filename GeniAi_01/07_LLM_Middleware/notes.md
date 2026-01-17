## Middleware:

Middlewares provides a way to more tightly control, what happens within a agent call.
Middlewares can be used to:
- Tracking agent behavior with logging, analytics and debugging.
- Transforming prompts, tool selection or output formatting.
- Adding retries, fallbacks and early termination logic.
- Enforcing security, compliance and access control policies.
- Applying rate limiting, caching and performance optimizations.
- Applying guardrails and PII detection.

### Summarization Middleware:
A middleware that summarizes long conversations to maintain context within token limits.
It automatically summarizes conversation history when approaching token limits,preserving 
recent messages while condensing older ones.

- Long running conversations that exceed context window.
- multi - turn dialogues with extensive history.
- Applications needing to maintain context over time.

### Human In The Loop Middleware:
Pause agent execution to get human feedback before proceeding, editing, rejecting or approving outputs.
Useful for high-stakes decisions, content moderation and quality assurance.
- High-stakes decision-making.
- Compliance workflows, where human oversight is required.
- Quality assurance workflows.
- Long -running tasks needing periodic human input.


