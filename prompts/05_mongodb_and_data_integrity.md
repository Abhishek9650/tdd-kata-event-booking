# 05 — MongoDB Persistence and Data Integrity

Help me review MongoDB data modelling and repository behaviour for Eventify.

Focus on:
- Persistent storage for users, events, and bookings.
- Unique email and event-code constraints implemented with database indexes, not only application-level checks.
- Correct handling of MongoDB `DuplicateKeyError`.
- Atomic seat reservation so concurrent requests cannot oversell an event.
- Correct seat restoration on cancellation.
- Event updates that do not reduce total seats below already-booked seats.
- Adding seats increases both total and available seats without changing booked-seat count.
- Booking price snapshots remain unchanged if an event's price changes later.
- Safe ObjectId parsing and clear not-found/invalid-ID responses.
- Index creation and application startup behaviour.

For each recommendation:
1. Explain the invariant it protects.
2. Show the exact repository or startup code affected.
3. Explain the relevant MongoDB operation and concurrency implications.
4. Propose tests that prove the invariant.
5. Distinguish what can be tested with mocks from what requires a real MongoDB integration test.

Do not claim multi-document operations are transactional unless a transaction is actually configured and supported by the MongoDB deployment.
