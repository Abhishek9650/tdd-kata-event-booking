# 04 — Test-Driven Development (Red-Green-Refactor)

Act as a TDD coach for Eventify. Help me implement **[FEATURE]** using a genuine Red-Green-Refactor cycle.

Before implementation:
1. Clarify the behaviour and acceptance criteria.
2. Inspect the current test file and existing implementation.
3. Propose one focused test for the smallest missing behaviour.
4. Explain why the test should fail against the current code.
5. Wait for me to run it and share the real failure.

Then:
6. Make the smallest production-code change that makes the test pass.
7. Ask me to rerun the focused test and share the result.
8. Refactor only after the test is green.
9. Rerun relevant tests and then the full suite.

Test important positive, negative, boundary, authorization, ownership, and persistence cases. Prefer deterministic tests and fakes/mocks where appropriate. Do not write a test that merely repeats the implementation or passes because it catches its own expected exception. Do not report tests as passing unless I provide actual output.
