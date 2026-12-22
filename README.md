
# TaskFlow – Shared Task Management System

## 1. Project Overview

TaskFlow is a web-based collaborative task management application designed to help individuals and small teams organise tasks, allocate responsibilities and monitor project progress through a centralised dashboard.

The application supports CRUD (Create, Read, Update and Delete) operations, user authentication, persistent database storage and shared task management.

### Academic Information

- University: University of Hertfordshire
- Module: Software Development 1
- Assignment: Assignment 2 – Mini Project 2
- Selected Project: Project A – Shared Task Management System
- Academic Year: 2026/2027
- Developer: Nuhammed Lawal

## 2. Project Links

- GitHub Repository: (https://github.com/Acewiddit/TaskFlow2.git)
- Live Application: Deployment partially completed

## 3. Project Objectives

- Develop a functional task management application.
- Implement complete CRUD functionality.
- Provide persistent database storage.
- Implement user registration and authentication.
- Enable collaboration between multiple registered users.
- Provide a clear and accessible dashboard.
- Apply appropriate software security measures.
- Use iterative development and version control.
- Prepare the application for online deployment.

## 4. Main Features

### Task Management

- Create new tasks.
- View existing tasks.
- Edit task information.
- Delete tasks with confirmation.
- Assign tasks to individuals.
- Set task deadlines.
- Assign Low, Medium or High priorities.
- Update task progress.

### Dashboard

The dashboard displays tasks across three categories:

- To Do
- In Progress
- Completed

The dashboard also displays statistics showing:

- Total Tasks
- To Do Tasks
- In Progress Tasks
- Completed Tasks

### User Authentication

- User registration.
- User login and logout.
- Password hashing.
- Duplicate username and email prevention.
- Password validation.
- Session management.
- Protected application routes.

### Multi-User Collaboration

Registered users can access the same shared workspace.

Tasks created or updated by one authenticated user become visible to other authenticated users when they refresh their dashboard.

The current application does not provide separate private workspaces or individual task ownership permissions.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Interface structure |
| CSS3 | Interface styling |
| JavaScript | Navigation and deletion confirmation |
| Jinja2 | Dynamic HTML templates |
| SQLite | Persistent database storage |
| Werkzeug | Password hashing and verification |
| Flask-WTF | CSRF protection |
| Git | Version control |
| GitHub | Remote source code repository |
| Visual Studio Code | Development environment |
| PythonAnywhere | Intended hosting platform |

## 6. System Architecture

TaskFlow uses a client-server architecture.

```text
User
  |
Web Browser
  |
HTTP Request / Response
  |
Flask Application
  |
SQLite Database
```

The browser sends requests to the Flask application.

Flask processes requests, validates submitted information, communicates with the database and renders HTML templates using Jinja2.

## 7. Project Structure

```text
TaskFlow2/
|
|-- app.py
|-- database.py
|-- test_database.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|
|-- static/
|   |-- style.css
|
|-- templates/
    |-- index.html
    |-- add_task.html
    |-- edit_task.html
    |-- login.html
    |-- register.html
```

### File Descriptions

| File | Description |
|---|---|
| app.py | Main Flask application and routes |
| database.py | Database connections and initialisation |
| test_database.py | Database testing |
| requirements.txt | Python dependencies |
| README.md | Project documentation |
| style.css | Application styling |
| index.html | Main dashboard |
| add_task.html | Task creation form |
| edit_task.html | Task editing form |
| login.html | User login interface |
| register.html | User registration interface |

## 8. Installation and Setup

### Prerequisites

- Python 3
- Git
- A web browser
- Visual Studio Code or another code editor

Python 3.13 was used during development and deployment preparation.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd TaskFlow2
```

Replace YOUR_GITHUB_REPOSITORY_URL with the actual repository URL.

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
python app.py
```

### Step 6: Open the Application

Open the following address in a web browser:

http://127.0.0.1:5000

The application initialises the required database tables automatically.

Register a test account before accessing the dashboard.

## 9. User Requirements

| ID | User Story | Priority | Status |
|---|---|---|---|
| US01 | As a user, I want to register an account. | Must | Completed |
| US02 | As a user, I want to log in securely. | Must | Completed |
| US03 | As a user, I want to create tasks. | Must | Completed |
| US04 | As a user, I want to view tasks. | Must | Completed |
| US05 | As a user, I want to edit tasks. | Must | Completed |
| US06 | As a user, I want to delete tasks. | Must | Completed |
| US07 | As a user, I want to assign priorities. | Should | Completed |
| US08 | As a user, I want to assign deadlines. | Should | Completed |
| US09 | As a user, I want to collaborate with other users. | Must | Completed locally |
| US10 | As a user, I want to monitor task statistics. | Should | Completed |
| US11 | As a user, I want to log out. | Must | Completed |
| US12 | As a user, I want to access the application online. | Must | In progress |

## 10. Database Design

The application uses an SQLite relational database containing two main tables.

### Tasks Table

| Attribute | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| title | TEXT | Task title |
| description | TEXT | Task description |
| assigned_to | TEXT | Assigned individual |
| priority | TEXT | Task priority |
| status | TEXT | Task progress |
| due_date | TEXT | Task deadline |

### Users Table

| Attribute | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| username | TEXT | Unique username |
| email | TEXT | Unique email address |
| password_hash | TEXT | Hashed password |
| created_at | TIMESTAMP | Account creation date |

The tables are not currently connected through foreign keys. All authenticated users access a shared task collection.

## 11. Application Routes

| Route | Method | Purpose |
|---|---|---|
| / | GET | Display dashboard |
| /register | GET, POST | Register an account |
| /login | GET, POST | Authenticate users |
| /logout | POST | Terminate user session |
| /add | GET, POST | Create tasks |
| /edit/<task_id> | GET, POST | Update tasks |
| /delete/<task_id> | POST | Delete tasks |

Dashboard and task management routes require authentication.

## 12. Agile Development Methodology

An Agile-inspired iterative development approach was used throughout the project.

Development was divided into smaller prototypes, allowing functionality to be implemented, tested and improved incrementally.

Each iteration involved:

1. Requirements analysis.
2. System design.
3. Implementation.
4. Testing.
5. Bug fixing.
6. Version control.
7. Evaluation.

The project was initially planned as a group assignment but development was subsequently continued individually.

## 13. Product Backlog

| ID | Development Activity | Priority | Status |
|---|---|---|---|
| PB01 | Requirements analysis | Must | Completed |
| PB02 | Dashboard design | Must | Completed |
| PB03 | Database integration | Must | Completed |
| PB04 | Task creation | Must | Completed |
| PB05 | Task retrieval | Must | Completed |
| PB06 | Task editing | Must | Completed |
| PB07 | Task deletion | Must | Completed |
| PB08 | Input validation | Must | Completed |
| PB09 | Task statistics | Should | Completed |
| PB10 | User registration | Must | Completed |
| PB11 | User authentication | Must | Completed |
| PB12 | Shared workspace | Must | Completed locally |
| PB13 | Password hashing | Must | Completed |
| PB14 | CSRF protection | Must | Implemented |
| PB15 | Online deployment | Must | In progress |
| PB16 | Login rate limiting | Should | Outstanding |
| PB17 | Restricted registration | Should | Outstanding |
| PB18 | Automated regression testing | Could | Future improvement |
| PB19 | Real-time updates | Could | Future improvement |
| PB20 | Project documentation | Must | Prepared |

## 14. Prototype Development

### Prototype 1 – Dashboard

Implemented:

- Application header.
- Dashboard layout.
- Task status columns.
- Statistical cards.
- Navigation controls.

Status: Completed.

### Prototype 2 – Database Integration

Implemented:

- SQLite database.
- Tasks table.
- Database connection functions.
- Persistent storage.
- Database testing.

Status: Completed.

### Prototype 3 – Create and Read Tasks

Implemented:

- Task creation form.
- Database insertion.
- Task retrieval.
- Dynamic task cards.
- Priority indicators.
- Input validation.
- Dashboard statistics.

Status: Completed.

### Prototype 4 – Update and Delete Tasks

Implemented:

- Task editing.
- Pre-filled editing forms.
- Status updates.
- Task deletion.
- Deletion confirmation.
- Updated dashboard counters.

Status: Completed.

### Prototype 5 – Authentication and Collaboration

Implemented:

- User registration.
- Login and logout.
- Password hashing.
- Protected routes.
- Shared task management.
- CSRF protection.
- Session management.

Status: Completed locally.

### Prototype 6 – Online Deployment

Completed activities:

- PythonAnywhere account creation.
- GitHub repository cloning.
- Python 3.13.4 environment setup.
- Virtual environment creation.
- Dependency installation.
- Flask application import verification.

Outstanding activities:

- Final WSGI configuration verification.
- Production security configuration.
- Public application testing.
- Remote multi-user testing.

Status: Partially completed.

## 15. Testing

Testing was conducted throughout development to identify errors and verify application functionality.

### Testing Summary

| Prototype | Test IDs | Recorded Tests | Reported Result |
|---|---|---|---|
| Prototype 1 | T01-T05 | 5 | Passed |
| Prototype 2 | T06-T11 | 6 | Passed |
| Prototype 3 | T12-T20 | 9 | Passed |
| Prototype 4 | T21-T32 | 12 | Passed |
| Prototype 5 | T33-T48 | 16 | Passed |
| Total | T01-T48 | 48 | Reported passed |

The results represent the recorded development tests and are not an independent security audit.

### Selected Functional Tests

| Test | Expected Result | Recorded Result |
|---|---|---|
| Dashboard loading | Dashboard displays correctly | Pass |
| Create valid task | Task appears on dashboard | Pass |
| Empty task title | Submission rejected | Pass |
| Whitespace-only title | Submission rejected | Pass |
| Edit task | Updated information displayed | Pass |
| Change task status | Task moves to correct column | Pass |
| Cancel deletion | Task remains available | Pass |
| Confirm deletion | Task removed | Pass |
| Restart application | Existing records retained | Pass |
| Register account | Account successfully created | Pass |
| Valid login | Dashboard access granted | Pass |
| Invalid login | Access rejected | Pass |
| Duplicate username | Registration rejected | Pass |
| Duplicate email | Registration rejected | Pass |
| Short password | Registration rejected | Pass |
| Mismatched passwords | Registration rejected | Pass |
| Unauthenticated dashboard access | Redirect to login | Pass |
| Password storage | Password stored as hash | Pass |
| Multi-user task creation | Both users can view task | Pass |
| Multi-user task editing | Both users can view changes | Pass |
| Explicit invalid CSRF token test | Request rejected | Not verified |
| Public deployment | Application accessible online | Not verified |

## 16. Bugs and Iterative Improvements

| Issue | Cause | Resolution |
|---|---|---|
| TemplateNotFound error | Incorrect template location | Moved HTML into templates directory |
| New Task button unavailable | Disabled button | Corrected button configuration |
| Tasks displayed incorrectly | Incorrect Jinja2 loop | Corrected task collections |
| Missing task action buttons | Incomplete template structure | Updated all task card loops |
| Invalid task titles | Insufficient validation | Added server-side validation |
| GitHub authentication error | Password authentication unsupported | Used Personal Access Token |

## 17. Security

The following security measures were implemented:

- Password hashing using Werkzeug.
- Parameterised SQL queries.
- Authentication-protected routes.
- CSRF protection using Flask-WTF.
- Server-side input validation.
- Unique usernames and email addresses.
- HTTP-only session cookies.
- SameSite cookie configuration.
- POST requests for task deletion and logout.
- Disabled Flask debug mode.

Production deployment requires a permanent secret key and HTTPS configuration.

Secret keys, access tokens and private account credentials must not be committed to GitHub.

The application is an academic prototype and is not yet suitable for unrestricted commercial use.

## 18. Version Control

Git and GitHub were used to manage the application source code throughout development.

Incremental commits were made as functionality was introduced and tested.

The repository commit history provides evidence of development progress.

Version control also allowed development to continue across a university computer and a personal laptop.

To view the development history:

```bash
git log --oneline
```

## 19. Individual Contribution

My contribution to the project included:

- Requirements analysis.
- Dashboard design.
- Frontend development.
- Backend development.
- Database implementation.
- CRUD functionality.
- User authentication.
- Security implementation.
- Functional testing.
- Debugging.
- GitHub version control.
- Deployment preparation.
- Project documentation.

Development was continued individually rather than through a full collaborative team workflow.

## 20. Project Limitations

- Public online deployment has not been verified.
- Task updates require a browser refresh.
- All registered users share the same workspace.
- No administrator or standard user roles.
- No task ownership restrictions.
- No detailed activity logs.
- No login rate limiting.
- Limited automated testing.
- No separate project workspaces.
- Limited formal usability and accessibility testing.

## 21. Future Improvements

- Complete and verify online deployment.
- Introduce role-based access control.
- Implement invitation-based registration.
- Add real-time task updates.
- Introduce multiple project workspaces.
- Add task search and filtering.
- Implement deadline notifications.
- Introduce login rate limiting.
- Develop automated integration tests.
- Improve mobile responsiveness and accessibility.
- Introduce activity logs.
- Consider PostgreSQL for larger-scale deployment.

## 22. Final Evaluation

TaskFlow successfully demonstrates the main functionality of a collaborative task management application in a local development environment.

The system supports complete CRUD operations, persistent database storage, authentication and shared task management.

Iterative development and testing helped identify and resolve implementation issues throughout the project.

Although public deployment and additional production security measures remain outstanding, the application provides a functional foundation for further development.

## 23. References

- Agile Manifesto: https://agilemanifesto.org/
- Python Documentation: https://docs.python.org/3/
- Flask Documentation: https://flask.palletsprojects.com/
- SQLite Documentation: https://www.sqlite.org/docs.html
- Jinja Documentation: https://jinja.palletsprojects.com/
- Werkzeug Documentation: https://werkzeug.palletsprojects.com/
- Flask-WTF Documentation: https://flask-wtf.readthedocs.io/
- Git Documentation: https://git-scm.com/doc
- GitHub Documentation: https://docs.github.com/
- PythonAnywhere Documentation: https://help.pythonanywhere.com/
- OWASP Security Guidance: https://cheatsheetseries.owasp.org/

## 24. Acknowledgements

Open-source libraries and technical documentation were used to support the development of this academic project.

OpenAI ChatGPT was used to assist with development guidance, code generation, debugging, testing plans and documentation drafting. The extent of assistance should be declared in accordance with the University's academic integrity and assessment requirements.

## 25. Academic Purpose

TaskFlow was developed as part of the Software Development 1 module at the University of Hertfordshire for academic assessment purposes.
