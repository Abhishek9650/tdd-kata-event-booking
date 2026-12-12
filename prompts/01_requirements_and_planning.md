# 01 — Requirements Analysis and Project Planning

I am building **Eventify**, an Event Ticket Booking System for a software engineering assessment.

Act as a senior software engineer and mentor. Help me translate the assessment requirements into an implementation plan without silently changing any requirement.

First:
1. Extract functional requirements, business rules, API routes, roles, and deliverables.
2. Separate mandatory requirements from optional enhancements.
3. Identify ambiguities, contradictions, and risks. Ask before making assumptions that affect compliance.
4. Create a traceability table: requirement → implementation location → test → evidence/demo.
5. Propose small milestones in a dependency-aware order.

Constraints:
- Explain concepts in beginner-friendly language, but do not oversimplify technical accuracy.
- Use Python with FastAPI for the backend, MongoDB for persistence, and React for the SPA.
- The current frontend uses Bootstrap 5; explicitly flag that the assessment specifies Tailwind and explain the compliance gap rather than claiming Bootstrap satisfies it.
- Use TDD for backend business logic.
- Do not claim a feature is complete until its code and tests have been inspected and run.

At the end, give me only the next actionable step and wait for my result.
