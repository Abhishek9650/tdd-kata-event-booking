# 06 — JWT Authentication and Role-Based Authorization

Review or implement authentication and authorization for Eventify.

Requirements:
- Users can register and log in.
- Passwords must be hashed; never store plaintext passwords.
- Login returns a signed JWT with appropriate expiry and claims.
- Protected routes validate the token and identify the current user.
- Admin-only operations require a trusted role from the authenticated account, not a role supplied in the request body.
- Users can view their own bookings.
- Only the owner of a booking can cancel it.

Please inspect the existing security, dependency, schema, service, and route files first. Explain:
1. Registration and login flow.
2. Password hashing and verification.
3. Token creation, expiry, and verification.
4. How the current-user dependency works.
5. How admin checks and booking ownership are enforced.
6. Security tests for missing, invalid, expired, non-admin, and wrong-owner cases.

Never ask me to reveal JWT secrets, passwords, or MongoDB connection strings. Do not weaken authorization to make a test pass.
