# Event Ticket Booking System

A full-stack web application for discovering events, booking tickets, managing bookings, and administering events. Built as part of the Incubyte TDD Kata assessment.

## Project Overview

The Event Ticket Booking System provides a platform where users can register, log in, browse upcoming events, search for events, book tickets, and manage their bookings.

Administrators can create, update, and delete events and manage event capacity.

## Technology Stack

### Backend
- Python 3
- FastAPI
- MongoDB Atlas
- PyMongo
- JWT authentication
- Pytest

### Frontend
- React
- Vite
- HTML5
- CSS3
- Bootstrap 5
- Axios
- React Router

## Features

### User Authentication
- User registration and login.
- JWT-based authentication.
- Role-based access for administrators.

### Event Management
- Create events as an administrator.
- Update event information.
- Delete events.
- Display upcoming events.
- Search and filter events.

### Ticket Booking
- Book multiple tickets.
- Validate ticket quantities.
- Check seat availability.
- Store booking details and booking-time ticket prices.
- Cancel eligible bookings.
- Restore available seats after cancellation.

### User Dashboard
- Browse available events.
- View personal bookings.
- Manage booking cancellations.

### Admin Dashboard
- Create, update, and delete events.
- Manage event information and capacity.

## Project Structure

```text
tdd-kata-event-booking/
│
├── backend/
│   ├── app/
│   │   ├── api/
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

## Prerequisites

Install the following before running the project:

- Python 3.10 or later
- Node.js and npm
- MongoDB Atlas account
- Git

## Backend Setup

1. Open a terminal in the project directory.

2. Navigate to the backend:

```bash
cd backend
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it on Windows Git Bash:

```bash
source .venv/Scripts/activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file inside the backend directory:

```env
MONGODB_URI=your_mongodb_connection_string
MONGODB_DATABASE=your_database_name
JWT_SECRET_KEY=your_secret_key
```

Use your own MongoDB Atlas connection string and a secure JWT secret. Never commit the `.env` file.

7. Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend address:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## Frontend Setup

Open another terminal.

1. Navigate to the frontend:

```bash
cd frontend
```

2. Install dependencies:

```bash
npm install
```

3. Start the development server:

```bash
npm run dev
```

Open the local URL displayed by Vite in your browser.

## Running Tests

Navigate to the backend directory and activate the virtual environment.

Run:

```bash
pytest -v
```

### Latest Test Result

**66 tests passed.**

The backend test suite covers authentication, repositories, event management, authorization, booking operations, and related application logic.

## Application Screenshots

Add screenshots of the actual running application in this section.

Suggested screenshots:

1. Login and registration.
2. Main event dashboard.
3. Event search and filtering.
4. Event booking.
5. My Bookings page.
6. Admin dashboard.
7. Event creation and editing.
8. API documentation.
9. Successful test execution.

Store screenshots in a folder such as `docs/screenshots/` and insert them here using Markdown image links.

Example:

```markdown
![Event Dashboard](docs/screenshots/event-dashboard.png)
```

## My AI Usage

### AI Tools Used

ChatGPT was used as an AI assistant during the development of this assessment.

### How AI Was Used

ChatGPT assisted with:

- Understanding the assessment requirements.
- Planning the backend and frontend architecture.
- Discussing REST API endpoint design.
- Understanding FastAPI, MongoDB, and React integration.
- Developing and reviewing backend functionality.
- Writing and improving automated tests.
- Debugging application issues.
- Understanding Git commands and version control.
- Preparing documentation and explaining implementation decisions.

### Reflection

Using AI helped me understand unfamiliar concepts, troubleshoot errors, and develop the application incrementally.

I used an iterative workflow: implementing a feature, running tests, reviewing errors, and improving the implementation.

AI assistance was useful for learning and problem-solving, but I still need to understand the code, test behavior, and explain the technical decisions made during development.

## Test-Driven Development

The project uses Pytest for backend testing.

The development process followed the Red-Green-Refactor approach:

- Red: Write tests that describe the expected behavior.
- Green: Implement functionality to pass the tests.
- Refactor: Improve the implementation while maintaining passing tests.

## Database

MongoDB Atlas is used as the persistent database.

The application stores user, event, and booking information.

## Version Control

Git and GitHub are used to track project changes. Descriptive commits document development progress.

## Assessment Submission

- GitHub Repository: [Add your public repository URL]
- Test Result: 66 passed
- AI Conversation History: `prompts/`

