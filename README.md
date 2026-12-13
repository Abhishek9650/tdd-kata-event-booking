# SnapSeat --- Your Moment. Your Seat.

A full-stack event ticket booking platform built with **React, FastAPI,
and MongoDB**. Discover events, book tickets, manage reservations, and
administer event capacity through a web application.

**Developed as part of the Incubyte Software Craftsperson Apprentice
assessment (TDD Kata).**

-   **Live Application:** https://tdd-kata-event-booking.vercel.app/
-   **GitHub Repository:**
    https://github.com/Abhishek9650/tdd-kata-event-booking

------------------------------------------------------------------------

## 1. Project Overview

SnapSeat is an event ticket booking system designed to provide a simple
experience for discovering events and managing ticket reservations.

Users can register, log in, browse upcoming events, search for events,
book multiple tickets, view their bookings, and cancel eligible
reservations.

Administrators can create, update, and delete events and manage event
capacity.

The project emphasizes clean code, automated testing, backend
validation, authentication, and an iterative Test-Driven Development
workflow.

## 2. Live Demo and Assessment Access

**Live Application:** https://tdd-kata-event-booking.vercel.app/

**GitHub Repository:**
https://github.com/Abhishek9650/tdd-kata-event-booking

### Administrator Demo Account

A dedicated administrator account is intended for assessment and
demonstration purposes.

-   **Admin Email:** `adim@example.com`
-   **Admin Password:** Admin12345

The administrator dashboard allows evaluators to explore event
management functionality, including:

-   Creating events.
-   Updating event details.
-   Deleting events.
-   Adding seats to existing events.
-   Managing event capacity.

**Security:** The demo password is intentionally not published in this
public repository. Share it directly with the evaluator through an
appropriate private channel. Verify the email spelling and confirm that
this account can log in to the deployed application before submission.

## 3. Technology Stack

### Backend

-   Python 3
-   FastAPI
-   MongoDB Atlas
-   PyMongo
-   JWT authentication
-   Pytest

### Frontend

-   React
-   Vite
-   HTML5
-   CSS3
-   Bootstrap 5
-   Axios
-   React Router

### Development and Deployment

-   Git and GitHub
-   Vercel --- frontend deployment
-   Render --- backend deployment
-   MongoDB Atlas --- database hosting

> **Assessment compliance note:** The assessment specifies Tailwind CSS.
> The current frontend uses Bootstrap 5, so this is a known
> technology-compliance gap. Bootstrap 5 should not be represented as
> satisfying the Tailwind requirement.

## 4. Features

### User Authentication

-   User registration and login.
-   JWT-based authentication.
-   Password hashing.
-   Role-based authorization.
-   Protected API operations.

### Event Management

-   Create events as an administrator.
-   Update event information.
-   Delete events.
-   Add seats to existing events.
-   Display upcoming events.
-   Search and filter events.

### Ticket Booking

-   Book multiple tickets.
-   Validate ticket quantities.
-   Check available seat capacity.
-   Prevent bookings that exceed available seats.
-   Store booking details and booking-time ticket prices.
-   Cancel eligible bookings.
-   Restore available seats after cancellation.

### User Dashboard

-   Browse available events.
-   View personal bookings.
-   Review booking information.
-   Cancel eligible bookings.
-   Refresh booking information after booking updates.

### Admin Dashboard

-   Create and manage events.
-   Update event details.
-   Delete events.
-   Manage event capacity.
-   Add seats to existing events.

## 5. Project Structure

``` text
tdd-kata-event-booking/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── tests/
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── prompts/
├── .gitignore
└── README.md
```

## 6. Prerequisites

Install the following before running the project:

-   Python 3.10 or later
-   Node.js and npm
-   MongoDB Atlas account
-   Git

## 7. Installation and Setup

### Backend Setup

1.  Clone the repository:

``` bash
git clone https://github.com/Abhishek9650/tdd-kata-event-booking.git
```

2.  Navigate to the project:

``` bash
cd tdd-kata-event-booking
```

3.  Navigate to the backend:

``` bash
cd backend
```

4.  Create a virtual environment:

``` bash
python -m venv .venv
```

5.  Activate it on Windows Git Bash:

``` bash
source .venv/Scripts/activate
```

6.  Install dependencies:

``` bash
pip install -r requirements.txt
```

7.  Create a `.env` file inside the backend directory:

``` env
MONGODB_URI=your_mongodb_connection_string
MONGODB_DATABASE=your_database_name
JWT_SECRET_KEY=your_secure_secret_key
FRONTEND_URL=http://localhost:5173
```

Use your own MongoDB Atlas connection string and a secure JWT secret.

**Important:** Never commit your `.env` file or expose database
credentials and secret keys.

8.  Start the backend:

``` bash
uvicorn app.main:app --reload
```

Backend address: `http://127.0.0.1:8000`

Interactive API documentation: `http://127.0.0.1:8000/docs`

### Frontend Setup

Open another terminal from the project root.

1.  Navigate to the frontend:

``` bash
cd frontend
```

2.  Install dependencies:

``` bash
npm install
```

3.  Configure the backend API URL if needed by creating a `.env` file:

``` env
VITE_API_BASE_URL=http://127.0.0.1:8000/api
```

4.  Start the development server:

``` bash
npm run dev
```

Open the local URL displayed by Vite in your browser.

## 8. Testing

The backend uses **Pytest** for automated testing.

Run the tests from the backend directory:

``` bash
pytest -v
```

### Latest Recorded Test Results

-   **66 tests passed** in the last recorded full-suite run.
-   A separate targeted add-seats test run reported **5 tests passed**.

These are historical results from earlier runs, not confirmation of the
current complete test suite. Run the full suite again before submission
and update this section with the actual result.

The test suite has covered areas including:

-   Authentication and registration.
-   User repositories.
-   Authentication dependencies.
-   API routes.
-   Event services and repositories.
-   Role-based authorization.
-   Event updates and deletion.
-   Booking services and repositories.
-   Event capacity management.

## 9. Test-Driven Development

The project uses the **Red-Green-Refactor** approach:

1.  **Red:** Write a test describing the expected behavior and confirm
    that it fails.
2.  **Green:** Implement the minimum functionality required to pass the
    test.
3.  **Refactor:** Improve code structure and readability while keeping
    the tests passing.

Pytest is used to verify application behavior and reduce regressions
during development.

## 10. Database

MongoDB Atlas is used as the persistent database.

The application stores:

-   User information and authentication-related data.
-   Event information and seat availability.
-   Booking information, ticket quantities, prices, timestamps, and
    statuses.

PyMongo is used to interact with MongoDB.

## 11. Deployment

The application uses separate frontend and backend hosting services.

  Component   Platform
  ----------- ---------------
  Frontend    Vercel
  Backend     Render
  Database    MongoDB Atlas

**Live application:** https://tdd-kata-event-booking.vercel.app/

The frontend communicates with the deployed backend through a
configurable API base URL.

## 12. Application Screenshots

Add screenshots of the actual running application here.

Suggested screenshots:

1.  Login and registration.
2.  Main event dashboard.
3.  Event search and filtering.
4.  Event booking.
5.  My Bookings page.
6.  Admin dashboard.
7.  Event creation and editing.
8.  API documentation.
9.  Successful test execution.

Store screenshots in `docs/screenshots/` and reference them using
Markdown:

``` markdown
![Event Dashboard](docs/screenshots/event-dashboard.png)
```

## 13. My AI Usage

### AI Tools Used

ChatGPT was used as an AI assistant during the development of this
assessment.

### How AI Was Used

AI assistance supported the development process in the following areas:

-   Understanding assessment requirements.
-   Planning backend and frontend architecture.
-   Discussing REST API design.
-   Understanding FastAPI, MongoDB, and React integration.
-   Developing and reviewing application functionality.
-   Writing and improving automated tests.
-   Debugging errors and investigating implementation issues.
-   Understanding Git commands and version control.
-   Improving documentation and understanding technical decisions.

### Development Approach

AI was used as a learning and problem-solving assistant rather than as a
replacement for understanding the implementation.

The development process involved implementing features incrementally,
running tests, examining failures, debugging issues, and improving the
code.

I remain responsible for understanding the implementation, validating
behavior, and explaining the technical decisions made during
development.

### Prompt Documentation

The `prompts/` directory contains selected AI prompts used during
development.

These curated examples are not a substitute for the complete, unedited
AI conversation history required by the assessment. Complete
conversation exports should be included separately in the format
requested by the assessment. Do not label curated prompts as original
conversation transcripts.

## 14. Version Control

Git and GitHub are used to manage source code and track development
progress.

Descriptive commits document feature development, bug fixes, testing,
and UI improvements.

**Repository:** https://github.com/Abhishek9650/tdd-kata-event-booking

## 15. Future Improvements and Compliance Work

Potential improvements and items requiring verification include:

-   Aligning the frontend styling framework with the assessment's
    Tailwind requirement.
-   Verifying exact API paths and HTTP methods against the assessment
    contract.
-   Verifying unique event-code enforcement on creation and update.
-   Strengthening concurrent booking and cancellation handling.
-   Adding more comprehensive integration tests.
-   Improving frontend responsiveness and accessibility.
-   Adding more detailed booking receipts.
-   Expanding automated frontend testing.

## 16. Assessment Submission

  --------------------------------------------------------------------------------------------
  Item                                Details
  ----------------------------------- --------------------------------------------------------
  Project                             SnapSeat --- Event Ticket Booking System

  Assessment                          Incubyte TDD Kata

  Backend                             FastAPI

  Frontend                            React + Vite

  Database                            MongoDB Atlas

  Testing                             Pytest

  Last recorded full-suite result     66 passed

  Live application                    https://tdd-kata-event-booking.vercel.app/

  GitHub repository                   https://github.com/Abhishek9650/tdd-kata-event-booking

  AI prompt examples                  `prompts/`
  --------------------------------------------------------------------------------------------

------------------------------------------------------------------------

**SnapSeat --- Your Moment. Your Seat.**
