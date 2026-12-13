# 01 --- Requirements Analysis and Project Planning

**Project:** SnapSeat --- Event Ticket Booking System\
**Assessment:** Incubyte TDD Kata\
**Status:** Planning baseline derived from the supplied assessment PDF
and the current project context.\
**Purpose:** Preserve the assessment requirements, map them to
implementation and tests, identify compliance gaps, and guide work in
dependency-aware milestones.

> **Important:** This document distinguishes assessment requirements
> from current project context and proposed implementation. A feature is
> not marked complete merely because it is described here. Completion
> requires inspecting the relevant code and running the relevant tests.

------------------------------------------------------------------------

## 1. Source of truth and technology decisions

The assessment PDF is the source of truth for mandatory requirements.

  -----------------------------------------------------------------------
  Area                    Assessment requirement  Project decision /
                                                  current context
  ----------------------- ----------------------- -----------------------
  Backend                 Choose                  Python + FastAPI
  language/framework      Node.js/TypeScript with 
                          Express/NestJS, Python  
                          with Django/FastAPI, or 
                          Ruby with Rails         

  Database                Persistent database;    MongoDB Atlas + PyMongo
                          in-memory database is   
                          insufficient            

  Authentication          Token-based             JWT
                          authentication,         
                          e.g. JWT                

  Frontend                HTML5, CSS3,            React + Vite; current
                          **Tailwind**, and React frontend uses Bootstrap
                                                  5

  Application type        Single-page application React SPA
                          (SPA)                   

  Backend testing         TDD,                    Pytest; verify
                          Red-Green-Refactor,     test-first evidence in
                          meaningful tests and    commit history
                          high coverage           

  Version control         Git, frequent           Git + GitHub
                          descriptive commits     

  AI transparency         AI co-author trailer on ChatGPT used; verify
                          every AI-assisted       each deliverable
                          commit; README section  independently
                          titled "My AI Usage";   
                          full AI histories in    
                          `prompts/`              
  -----------------------------------------------------------------------

### Explicit frontend compliance gap

The assessment explicitly requires **Tailwind**. The current SnapSeat
frontend uses **Bootstrap 5**. Bootstrap does not satisfy the Tailwind
requirement, even if the application is visually polished and
responsive.

This is a known compliance gap. Do not describe Bootstrap as equivalent
to Tailwind. Decide whether to migrate the frontend to Tailwind before
submission. Until then, record the frontend as partially compliant with
the specified technology requirement.

------------------------------------------------------------------------

## 2. Functional requirements

### 2.1 Authentication

1.  A user must be able to register.
2.  A user must be able to log in.
3.  The backend must issue/use token-based authentication, such as JWT,
    to secure protected endpoints.
4.  Authorization must distinguish administrators from ordinary users
    where the assessment specifies admin-only operations.

### 2.2 Event management and discovery

1.  An administrator can create an event.
2.  Users can retrieve a list of upcoming events.
3.  Users can search events by:
    -   Name
    -   Venue
    -   Category
    -   Date range
    -   Price range
4.  An administrator can update event details.
5.  An administrator can delete an event.
6.  An administrator can add seats to an existing event.

Each event must have: - A unique ID. - A unique event code. - Name. -
Venue. - Category (examples in the assessment: concert, conference,
sports, theatre). - Date and time. - Ticket price. - Number of seats
available.

### 2.3 Ticket booking

1.  An authenticated user can book tickets for an event.
2.  The booking request carries the number of tickets, for example
    `{ "tickets": 2 }`.
3.  Available seats decrease by the number of tickets successfully
    booked.
4.  The system must enforce the ticket-count and event-date business
    rules.
5.  Each successful booking must be persisted with all required booking
    details.

### 2.4 Booking history and cancellation

1.  An authenticated user can view their own bookings.
2.  A user can cancel only a booking they made.
3.  Cancellation is allowed only before the event starts.
4.  Cancellation changes the booking status to `cancelled`.
5.  Cancellation returns the booked tickets to the event's
    available-seat count.
6.  A booking cannot be cancelled more than once.

### 2.5 Frontend SPA

The frontend must provide: - User registration and login forms. - A
dashboard/homepage showing upcoming events. - Event search and
filtering. - A Book button on each event. - Ticket quantity selection. -
A disabled Book button when an event is sold out or has already
started. - A My Bookings page showing the logged-in user's bookings. - A
Cancel button only for bookings that remain eligible for cancellation. -
Admin forms/UI to create, update, and delete events, and add seats. -
Visually appealing, responsive design and a good user experience.

------------------------------------------------------------------------

## 3. Business rules and validation

  -----------------------------------------------------------------------
  ID                      Rule                    Expected behavior
  ----------------------- ----------------------- -----------------------
  BR-01                   Unique event code       No two events may share
                                                  an event code. Creating
                                                  or updating an event
                                                  with a duplicate code
                                                  must be rejected with a
                                                  clear error.

  BR-02                   Ticket quantity is an   Reject fractional
                          integer                 ticket quantities.

  BR-03                   Minimum ticket quantity Reject quantities below
                                                  1.

  BR-04                   Sufficient capacity     Reject a booking if
                                                  requested tickets
                                                  exceed available seats.

  BR-05                   Failed booking does not Invalid booking
                          change capacity         requests must not alter
                                                  available seats.

  BR-06                   No past-event booking   An event whose date and
                                                  time have already
                                                  passed cannot be
                                                  booked.

  BR-07                   Booking price snapshot  Store total price as
                                                  the ticket price at
                                                  booking time multiplied
                                                  by the number of
                                                  tickets. Later
                                                  event-price changes
                                                  must not rewrite the
                                                  historical booking
                                                  total.

  BR-08                   Booking record          Store user, event,
                                                  ticket quantity, total
                                                  price, booking
                                                  date/time, and status
                                                  (`confirmed` or
                                                  `cancelled`).

  BR-09                   Booking ownership       Only the user who made
                                                  a booking can cancel
                                                  it.

  BR-10                   Cancellation deadline   Cancellation is allowed
                                                  only before the event
                                                  starts.

  BR-11                   Cancellation state      Cancellation marks the
                                                  booking as cancelled
                                                  and restores its
                                                  tickets to available
                                                  seats.

  BR-12                   No duplicate            A cancelled booking
                          cancellation            cannot be cancelled
                                                  again.
  -----------------------------------------------------------------------

**Engineering note:** Seat decrement and cancellation seat restoration
should be designed to avoid inconsistent capacity under concurrent
requests. The assessment requires correct capacity behavior; the
specific concurrency strategy is an implementation decision, not an
extra assessment requirement.

------------------------------------------------------------------------

## 4. Roles and permissions

The assessment names two permission categories: Admin and the user who
is logged in / the user who owns a booking.

  -----------------------------------------------------------------------
  Action                 Ordinary authenticated                     Admin
                                           user 
  ------------------- ------------------------- -------------------------
  Register / log in                         Yes                       Yes

  View upcoming                             Yes                       Yes
  events                                        

  Search events                             Yes                       Yes

  Book tickets         Yes, subject to business       Assessment does not
                                          rules explicitly exclude admins

  View own bookings                         Yes        Yes, for their own
                                                                 bookings

  Cancel own eligible                       Yes        Yes, for their own
  booking                                                        bookings

  Create event                               No                       Yes

  Update event                               No                       Yes

  Delete event                               No                       Yes

  Add seats                                  No                       Yes
  -----------------------------------------------------------------------

**Permission boundary:** Admin-only event operations must be protected
on the backend, not merely hidden in the frontend. Booking cancellation
must verify ownership on the backend.

**Clarification to resolve:** The assessment does not explicitly say
whether admins may also book tickets as ordinary users. Do not add an
admin booking restriction without a deliberate decision.

------------------------------------------------------------------------

## 5. Required API contract

The routes below preserve the exact paths and HTTP methods specified in
the assessment. `:id` means the event or booking identifier supplied in
the URL.

  -----------------------------------------------------------------------------------
  Area              Method            Required route                Access / purpose
  ----------------- ----------------- ----------------------------- -----------------
  Auth              POST              `/api/auth/register`          Register a user

  Auth              POST              `/api/auth/login`             Log in and obtain
                                                                    authentication
                                                                    token

  Events            POST              `/api/events`                 Admin only ---
                                                                    create event

  Events            GET               `/api/events`                 List upcoming
                                                                    events

  Events            GET               `/api/events/search`          Search by name,
                                                                    venue, category,
                                                                    date range, or
                                                                    price range

  Events            PUT               `/api/events/:id`             Admin only ---
                                                                    update event

  Events            DELETE            `/api/events/:id`             Admin only ---
                                                                    delete event

  Booking           POST              `/api/events/:id/book`        Authenticated
                                                                    user --- book
                                                                    tickets; body
                                                                    includes
                                                                    `tickets`

  Event capacity    POST              `/api/events/:id/add-seats`   Admin only ---
                                                                    add seats; body
                                                                    includes `seats`

  Bookings          GET               `/api/bookings/me`            Authenticated
                                                                    user --- list own
                                                                    bookings

  Bookings          POST              `/api/bookings/:id/cancel`    Booking owner ---
                                                                    cancel an
                                                                    eligible booking
  -----------------------------------------------------------------------------------

### API contract cautions

-   Preserve `POST` for cancellation. A `PATCH` route is not the same
    API contract.
-   Preserve the booking path `/api/events/:id/book`. A nested
    `/api/bookings/events/:id/book` route is not the specified path.
-   Preserve `/api/events/:id/add-seats` and the `seats` request field.
-   The assessment does not prescribe exact query parameter names for
    search. Choose and document them, ensuring all five search
    dimensions are supported.
-   The assessment gives examples of request bodies but does not define
    response JSON schemas or exact HTTP status codes. Define these
    consistently and test them.

**Known route mismatch from the latest project context (verify against
current code before changing):** - Previously reported booking route:
`POST /api/bookings/events/{event_id}/book`. - Previously reported
cancellation route: `PATCH /api/bookings/{booking_id}/cancel`. -
Assessment-required routes: `POST /api/events/{id}/book` and
`POST /api/bookings/{id}/cancel`.

These are potential compliance gaps until the current backend and
frontend callers are inspected and reconciled.

------------------------------------------------------------------------

## 6. Mandatory requirements vs optional enhancements

### Mandatory --- explicitly required by the assessment

-   One of the permitted backend technology choices.
-   Persistent database (not in-memory only).
-   User registration and login.
-   Token-based authentication protecting appropriate endpoints.
-   All listed API routes and HTTP methods.
-   Admin-only event create, update, delete, and add-seats operations.
-   Event fields, including unique event code.
-   Event search by all five specified dimensions.
-   All booking and cancellation business rules.
-   React SPA using HTML5, CSS3, **Tailwind**, and React.
-   Required frontend user and admin workflows.
-   Responsive, visually appealing user experience.
-   Backend TDD with a visible Red-Green-Refactor pattern and meaningful
    test coverage.
-   Clean, readable, maintainable code.
-   Frequent descriptive Git commits.
-   AI co-author trailer on every AI-assisted commit.
-   README with the exact heading **My AI Usage**, describing tools, how
    they were used, and workflow reflection.
-   Public Git repository link or Git bundle.
-   README setup/run instructions for frontend and backend.
-   Actual application screenshots in README.
-   Test report showing test results.
-   Complete AI chat histories in root-level `prompts/`, exactly as
    exported/saved or copied in full; do not summarize, edit, or convert
    them. Credentials, personal information, and local file paths may be
    redacted.
-   Fresh repository for this kata; first commit dated after receiving
    the assessment.
-   No plagiarism or copied submissions.

### Optional --- explicitly identified as optional or not required

-   Live deployment link: the assessment calls this optional "Brownie
    Points".
-   Additional UI polish beyond the required responsive and visually
    appealing experience.
-   Extra filters or features not listed in the assessment.
-   Additional frontend automation tests, analytics, notifications,
    receipts, or other enhancements.

Optional improvements must not delay or replace mandatory compliance
work.

------------------------------------------------------------------------

## 7. Deliverables and evidence checklist

  -----------------------------------------------------------------------
  Deliverable             Assessment expectation  Evidence to prepare
  ----------------------- ----------------------- -----------------------
  Source repository       Public GitHub           Working repository URL
                          repository or Git       or verified bundle
                          bundle                  

  README                  Project explanation and `README.md`
                          local setup/run         
                          instructions for both   
                          apps                    

  Screenshots             Final application in    Real screenshots
                          action                  embedded in README

  AI usage                Detailed `My AI Usage`  README section
                          section                 

  Test report             Results of test suite   Fresh full test
                                                  output/report

  AI chat history         Every                   Exported/copied files
                          assessment-related      in root `prompts/`
                          session, full and       
                          unedited                

  Git history             Descriptive commits; AI Commit log and trailers
                          co-author on every      
                          AI-assisted commit      

  Fresh submission        New repository and      Repository history
                          first commit after      
                          assessment received     

  Live deployment         Optional bonus          Deployed URL, if
                                                  maintained
  -----------------------------------------------------------------------

**Critical distinction:** A curated prompt library or selected prompt
examples are not a substitute for the complete AI conversation histories
required by the assessment.

------------------------------------------------------------------------

## 8. Requirement traceability matrix

The implementation locations below are proposed or based on the current
project structure previously discussed. They are not proof that a
requirement is implemented. Inspect current files and run the named
tests before changing a status to verified.

  ------------------------------------------------------------------------------------------------------------------------------
  Req ID         Requirement          Expected implementation location            Test to create/run    Evidence/demo
  -------------- -------------------- ------------------------------------------- --------------------- ------------------------
  AUTH-01        Register user        `backend/app/api/routes/auth_routes.py`,    Registration          Register a new account;
                                      `backend/app/services/auth_service.py`,     route/service tests:  API response
                                      user repository and user schema             valid registration,   
                                                                                  invalid input,        
                                                                                  duplicate account     

  AUTH-02        Log in               `backend/app/api/routes/auth_routes.py`,    Login tests: valid    Login form and `/docs`
                                      `backend/app/services/auth_service.py`      credentials, invalid  response
                                                                                  credentials, token    
                                                                                  creation              

  AUTH-03        Token protection     `backend/app/core/` authentication/security Missing, invalid, and Protected API request
                                      modules and protected routes                valid token tests     with/without token

  AUTH-04        Admin authorization  Auth dependencies and event routes/services Ordinary user denied; Try admin action as each
                                                                                  admin allowed         role

  EVT-01         Create event         `backend/app/api/routes/event_routes.py`,   Admin create          Admin create-event form
                                      event schema/service/repository             succeeds; non-admin   and API
                                                                                  denied; validation    
                                                                                  tests                 

  EVT-02         List upcoming events Event route/service/repository              Upcoming events       Homepage and
                                                                                  returned; past events `GET /api/events`
                                                                                  excluded              

  EVT-03         Search all specified Event route/service/repository              Separate tests for    Search/filter UI and API
                 fields                                                           name, venue,          requests
                                                                                  category, date range, 
                                                                                  price range, and      
                                                                                  combinations          

  EVT-04         Update event         Event route/service/repository              Admin update;         Admin edit form and API
                                                                                  non-admin denied;     
                                                                                  missing event;        
                                                                                  duplicate event code  

  EVT-05         Delete event         Event route/service/repository              Admin delete;         Admin delete flow
                                                                                  non-admin denied;     
                                                                                  missing event         

  EVT-06         Unique event code    Event schema/service/repository and         Duplicate code on     Duplicate-code API test
                                      database uniqueness enforcement             create and update     and UI error
                                                                                  rejected; existing    
                                                                                  event may retain its  
                                                                                  own code              

  EVT-07         Add seats            `backend/app/api/routes/event_routes.py`    Admin adds valid      Add-seats admin control
                                      and event service/repository                seats; non-admin      
                                                                                  denied; invalid seat  
                                                                                  count rejected        

  BOOK-01        Book event at        Booking route/service/repository; required  Route contract test;  Book from event card and
                 required route       path is `/api/events/:id/book`              successful booking    API

  BOOK-02        Ticket count is      Booking schema/service                      Reject zero,          Validation error shown
                 integer \>= 1                                                    negative, fractional, in UI/API
                                                                                  malformed quantities  

  BOOK-03        Quantity cannot      Booking service/repository                  Over-capacity booking Attempt to book more
                 exceed availability                                              rejected; seat count  than available
                                                                                  unchanged             

  BOOK-04        Past event cannot be Booking service                             Past event rejected;  Attempt booking a past
                 booked                                                           boundary-time tests   event

  BOOK-05        Seat count decreases Booking service/repository                  Successful booking    Compare event
                                                                                  reduces seats by      availability
                                                                                  exact quantity        before/after

  BOOK-06        Booking record and   Booking schema/service/repository           Assert user, event,   Database record and My
                 price snapshot                                                   quantity, total,      Bookings
                                                                                  timestamp, and        
                                                                                  status; price         
                                                                                  snapshot remains      
                                                                                  unchanged after event 
                                                                                  price update          

  BOOK-07        List current user's  Booking route/service/repository            Returns only          My Bookings page and
                 bookings                                                         authenticated user's  `GET /api/bookings/me`
                                                                                  bookings              

  BOOK-08        Cancel only own      Booking route/service/repository; required  Owner can cancel;     Cancel own booking;
                 booking at required  method is POST                              another user is       attempt another user's
                 route                                                            denied; route         booking
                                                                                  contract test         

  BOOK-09        Cancellation only    Booking service                             Before-start          Attempt cancellation
                 before event starts                                              cancellation          around event start
                                                                                  succeeds;             
                                                                                  at/after-start        
                                                                                  cancellation rejected 

  BOOK-10        Cancellation         Booking service/repository                  Status becomes        Compare booking status
                 restores seats and                                               cancelled; seats      and available seats
                 changes status                                                   restored exactly once 

  BOOK-11        Cannot cancel twice  Booking service                             Second cancellation   Repeat cancellation
                                                                                  rejected; no          request
                                                                                  additional seat       
                                                                                  restoration           

  UI-01          Registration and     `frontend/src/` authentication components   Manual or frontend    Registration/login
                 login forms                                                      tests for validation  screenshots
                                                                                  and auth state        

  UI-02          Upcoming-event       `frontend/src/App.jsx` and related          Verify loading,       Homepage screenshot
                 dashboard            styles/components                           empty, and populated  
                                                                                  states                

  UI-03          Search/filter UI     Event listing/search components             Verify each search    Search/filter
                                                                                  dimension against API demonstration
                                                                                  behavior              

  UI-04          Book button disabled Event card and booking UI in                Verify disabled state UI screenshots/test
                 for sold-out or      `frontend/src/`                             for zero seats and    
                 started events                                                   started event         

  UI-05          My Bookings and      `frontend/src/MyBookings.jsx` and styles    Verify own bookings,  My Bookings
                 eligible cancel                                                  eligibility,          screenshot/demo
                 action                                                           cancellation, refresh 

  UI-06          Admin event forms    Admin dashboard in `frontend/src/App.jsx`   Verify admin forms    Admin dashboard
                 and add seats        or extracted components                     and non-admin access  screenshot/demo
                                                                                  restrictions          

  UI-07          Tailwind technology  Frontend package/configuration and          Inspect               `package.json`, config,
                 requirement          component styles                            dependencies/build    UI evidence
                                                                                  and confirm Tailwind  
                                                                                  is used               

  TDD-01         Red-Green-Refactor   Backend tests and Git history               Review commits        Commit history and test
                                                                                  showing test-first    report
                                                                                  progression and       
                                                                                  passing tests         

  CODE-01        Clean code and       Backend/frontend modules                    Review naming,        Code review
                 maintainability                                                  separation of         
                                                                                  concerns, validation, 
                                                                                  error handling        

  GIT-01         Frequent descriptive Git history                                 Inspect commit        `git log`
                 commits                                                          messages and          
                                                                                  chronology            

  AI-01          AI co-author trailer AI-assisted commits                         Inspect every         `git log`
                                                                                  AI-assisted commit    
                                                                                  trailer               

  AI-02          README My AI Usage   `README.md`                                 Check required        README
                                                                                  heading and three     
                                                                                  content areas         

  AI-03          Full AI histories    Root `prompts/`                             Compare sessions used `prompts/` contents
                                                                                  with files/exports    
                                                                                  present; ensure not   
                                                                                  summarized or edited  

  DEL-01         Setup/run            `README.md`                                 Follow instructions   Successful local setup
                 instructions                                                     from a clean          
                                                                                  environment           

  DEL-02         Screenshots          `README.md`, `docs/screenshots/`            Verify images are     Rendered README
                                                                                  real and render       

  DEL-03         Test report          Test report file or README section          Run complete suite    Fresh full test result
                                                                                  and save output       

  DEL-04         Fresh repository     Git repository history                      Verify first commit   Git log
                                                                                  date and repository   
                                                                                  provenance            

  DEL-05         Submission method    GitHub repository or Git bundle             Verify public access  Submission link/file
                                                                                  or run                
                                                                                  `git bundle verify`   
  ------------------------------------------------------------------------------------------------------------------------------

------------------------------------------------------------------------

## 9. Ambiguities, contradictions, and risks

These items should be resolved deliberately rather than silently
assumed.

  --------------------------------------------------------------------------------
  ID                Issue                      Why it matters    Safe handling /
                                                                 question
  ----------------- -------------------------- ----------------- -----------------
  AMB-01            The assessment labels the  Public browsing   Confirm intended
                    Events endpoints           vs authenticated  access policy; do
                    "Protected" but does not   browsing changes  not infer from
                    explicitly say whether     API and UI        the label alone.
                    `GET /api/events` and      behavior.         
                    `GET /api/events/search`                     
                    require login.                               

  AMB-02            The assessment says each   Affects event     Decide whether
                    event has a unique ID and  schema,           admins enter
                    event code but does not    create/update     codes or the
                    define whether the event   forms, and        backend generates
                    code is user-entered or    uniqueness tests. them. The
                    generated.                                   uniqueness rule
                                                                 is mandatory
                                                                 either way.

  AMB-03            Search dimensions are      API contract      Define documented
                    listed, but query          could be          parameter names
                    parameter names and        implemented       and exact
                    matching behavior are not  inconsistently.   date/price
                    specified.                                   boundary
                                                                 behavior.

  AMB-04            Admin booking permissions  Could             Treat admin
                    are not specified.         accidentally      booking as
                                               impose an extra   undecided; do not
                                               restriction.      forbid it without
                                                                 a decision.

  AMB-05            Exact response schemas and Frontend and      Define consistent
                    HTTP status codes are not  tests need stable REST responses
                    specified.                 contracts.        and document
                                                                 them; do not
                                                                 claim the
                                                                 assessment
                                                                 mandated a
                                                                 specific status
                                                                 code.

  AMB-06            "All upcoming events" and  Date comparisons  Choose a
                    "event cannot be booked    can fail around   consistent
                    once it has passed" do not timezone          timezone strategy
                    fully define timezone      boundaries.       and test boundary
                    handling.                                    cases.

  RISK-01           Current frontend uses      Direct technology Plan and complete
                    Bootstrap 5, while         compliance gap.   a Tailwind
                    assessment mandates                          migration or
                    Tailwind.                                    explicitly accept
                                                                 the risk; do not
                                                                 claim Bootstrap
                                                                 satisfies it.

  RISK-02           Previously reported        Automated         Inspect current
                    booking and cancellation   assessment tests  route definitions
                    routes differ from the     may call the      and frontend API
                    required paths/methods.    specified         calls; align both
                                               endpoints.        with the
                                                                 assessment
                                                                 contract.

  RISK-03           Unique event code          Mandatory         Inspect schema,
                    enforcement has not been   business rule may service,
                    confirmed in the current   be missing.       repository, and
                    implementation.                              database index;
                                                                 add create/update
                                                                 duplicate tests.

  RISK-04           Previously recorded test   These results do  Run the entire
                    result was 66 passed, with not prove the     suite from the
                    a separate targeted        current complete  current commit
                    add-seats run of 5 passed. suite passes or   and save the
                                               establish a       result.
                                               current total.    

  RISK-05           The `prompts/` directory   Assessment        Add full
                    was previously described   requires          exports/copies;
                    as containing curated      complete,         do not submit
                    prompt examples.           unedited          curated prompts
                                               histories of      as a substitute.
                                               every assessment  
                                               session.          

  RISK-06           The assessment requires    Empty screenshot  Capture actual
                    screenshots and a test     placeholders or   app screens and
                    report.                    an                produce a fresh
                                               unsubstantiated   test report.
                                               test count may    
                                               make deliverables 
                                               incomplete.       

  RISK-07           The assessment requires a  Reused repository Verify the
                    fresh repository and a     history can cause repository was
                    first commit after         rejection.        created for this
                    receipt.                                     kata and inspect
                                                                 its first commit
                                                                 date.

  RISK-08           Booking and cancellation   Partial updates   Design and test
                    can involve multiple       or concurrent     safe update
                    database updates.          requests can      behavior; do not
                                               corrupt seat      assume two
                                               counts.           independent
                                                                 writes are
                                                                 atomic.
  --------------------------------------------------------------------------------

### Decisions to record

Before making compliance-affecting assumptions, record decisions for: 1.
Public vs authenticated access for event listing and search. 2.
User-entered vs generated event codes. 3. Search query parameter names
and date/price boundary semantics. 4. Whether admins may book tickets.
5. Timezone convention for event start and booking/cancellation checks.
6. Tailwind migration plan.

------------------------------------------------------------------------

## 10. Dependency-aware implementation milestones

Work in small increments. Each backend business-rule milestone follows
Red-Green-Refactor.

  -----------------------------------------------------------------------------
  Milestone         Work                    Depends on        Exit evidence
  ----------------- ----------------------- ----------------- -----------------
  M0 --- Baseline   Preserve assessment     None              Written decisions
  and decisions     PDF; inspect                              and repository
                    repository; resolve the                   baseline
                    six decisions above;                      
                    record current gaps                       

  M1 --- Project    Confirm FastAPI app,    M0                Backend starts,
  foundation        MongoDB connection,                       frontend starts,
                    environment                               persistent DB
                    configuration, React                      connection
                    SPA, and local run                        verified
                    instructions                              

  M2 ---            Register/login,         M1                Auth and role
  Authentication    password hashing, JWT,                    tests pass
  and roles         current-user                              
                    dependency, admin                         
                    authorization                             

  M3 --- Event data Event model/schema,     M2                CRUD,
  and admin CRUD    unique event code,                        duplicate-code,
                    create/update/delete,                     and authorization
                    admin-only enforcement                    tests pass

  M4 --- Event      Upcoming events and     M3                Search tests for
  discovery         search by all five                        every dimension
                    required dimensions                       pass

  M5 --- Seat       Admin add-seats route   M3                Add-seats tests
  capacity          and validation                            pass
  management                                                  

  M6 --- Booking    Required booking route; M2, M3            Booking service
  rules             integer quantity,                         and route tests
                    capacity, past-event                      pass
                    rule, seat decrement,                     
                    booking snapshot                          

  M7 --- Booking    My bookings, owner-only M6                Cancellation and
  history and       cancellation,                             ownership tests
  cancellation      before-start rule,                        pass
                    status transition, seat                   
                    restoration,                              
                    duplicate-cancel                          
                    prevention                                

  M8 --- Frontend   Auth, event             M2--M7            End-to-end manual
  workflows         discovery/search,                         walkthrough
                    booking, My Bookings,                     
                    cancellation, admin                       
                    management                                

  M9 --- Frontend   Migrate Bootstrap       M8 or parallel    Tailwind
  technology        styling/components to   after component   configured and
  compliance        Tailwind as needed      structure is      used; build
                    while preserving UI     stable            succeeds
                    behavior                                  

  M10 --- Quality   Full tests, coverage    M0--M9            Deliverables
  and evidence      review, screenshots,                      checklist
                    README, test report, AI                   verified
                    histories, commit audit                   

  M11 ---           Clone into a clean      M10               Clean setup
  Submission        folder/environment,                       succeeds and
  rehearsal         follow README, verify                     submission
                    public repo or Git                        artifact is
                    bundle                                    verified
  -----------------------------------------------------------------------------

------------------------------------------------------------------------

## 11. Definition of done

A requirement is marked **Verified** only when all applicable conditions
are met:

1.  The implementation exists in the expected location.
2.  The implementation matches the assessment's route, method, data,
    permission, or UI requirement.
3.  A meaningful automated test exists for backend behavior.
4.  The test has been run successfully against the current code.
5.  Relevant frontend behavior has been manually or automatically
    checked.
6.  Evidence is available where the assessment asks for it.

Use these status labels in future updates:

-   **Not started** --- no implementation evidence inspected.
-   **In progress** --- implementation or tests are incomplete.
-   **Implemented, unverified** --- code appears present, but required
    tests/evidence have not been run.
-   **Verified** --- code inspected and relevant tests/evidence checked.
-   **Blocked** --- requires a decision, dependency, or external action.

------------------------------------------------------------------------

## 12. Current known project context --- not a verification report

The following items were reported in earlier project work. They are
useful starting points but must be rechecked against the current
repository:

-   Backend stack: Python, FastAPI, MongoDB Atlas, PyMongo, JWT, and
    Pytest.
-   Frontend stack: React, Vite, and Bootstrap 5.
-   Frontend deployment: Vercel.
-   Backend deployment: Render.
-   Database hosting: MongoDB Atlas.
-   Previously reported full backend test run: 66 passed.
-   A separate add-seats test run: 5 passed.
-   Previously reported route shapes differ from the assessment's
    required booking and cancellation routes.
-   Unique event code support has not been confirmed.
-   The prompt examples in `prompts/` were described as curated
    examples, not complete unedited AI conversation histories.

No item in this section should be treated as currently verified until it
is inspected and tested.

------------------------------------------------------------------------

## 13. Immediate next step

**Inspect the current backend route definitions and compare them with
the exact API contract in Section 5.**

Start with: - `backend/app/api/routes/auth_routes.py` -
`backend/app/api/routes/event_routes.py` -
`backend/app/api/routes/booking_routes.py`

Do not change code yet. Record the actual HTTP method and path for every
route, especially: - `POST /api/events/{id}/book` -
`POST /api/bookings/{id}/cancel` - `POST /api/events/{id}/add-seats`

Then share the route definitions or the output of your route inspection.
We will resolve route compliance before moving to the next milestone.
