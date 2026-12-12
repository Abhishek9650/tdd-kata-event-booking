# 03 — Backend REST API Development

Help me implement or review one Eventify backend feature at a time.

Assessment domain:
- User registration and login with JWT.
- Admin-only event creation, update, deletion, and adding seats.
- Public/upcoming event listing and filtering by name, venue, category, date range, and price range.
- Booking tickets with integer quantity >= 1 and no more than available seats.
- Reject booking for past events.
- Store user, event, ticket count, total price at booking-time price, booking timestamp, and status.
- Only the booking owner may cancel, only before the event starts.
- Cancellation must mark the booking cancelled and return seats; a booking cannot be cancelled twice.
- Event codes must be unique, including on event updates.

For the feature I provide:
1. Restate the relevant requirement and expected HTTP contract.
2. Inspect the existing code before proposing edits.
3. Identify validation, authorization, persistence, and error cases.
4. Keep route handlers thin; put business rules in services and persistence in repositories.
5. Provide the smallest coherent code change with exact file path.
6. Explain the code and how I can manually verify it.
7. Identify any mismatch between current routes and the assessment's exact paths/methods.

Do not rewrite unrelated files or claim production-grade guarantees without evidence. Ask me to run the tests and share the actual output.
