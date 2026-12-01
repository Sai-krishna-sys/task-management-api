# Task Management API

A RESTful Task Management API built using **Python, FastAPI, and SQLite**, with the assistance of the OpenCode AI coding agent.

This project provides endpoints to create, retrieve, update, and delete tasks, with input validation and automated testing.

## Features

- Create a new task
- Retrieve all tasks
- Retrieve a task by ID
- Update an existing task
- Delete a task
- Input validation using Pydantic
- SQLite database integration
- Proper HTTP status codes and error handling
- Automated API tests using Pytest

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| SQLite | Database |
| Pydantic | Data validation |
| Pytest | Automated testing |
| Uvicorn | ASGI server |
| OpenCode | AI coding agent |

## Project Structure

```text
task-management-api/
│
├── app/
│   ├── main.py
│   ├── models/
│   ├── schemas/
│   ├── routes/
│   └── database/
│
├── tests/
│   └── test_tasks.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: The structure above is illustrative. Your actual folder and file names may differ.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sai-krishna-sys/task-management-api.git
```

### 2. Navigate to the project directory

```bash
cd task-management-api
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

The backend will run at:

`http://127.0.0.1:8000`

## API Documentation

FastAPI provides interactive Swagger documentation.

Open:

`http://127.0.0.1:8000/docs`

You can execute and test all API endpoints directly through Swagger UI.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks` | Create a new task |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a task by ID |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Task Data Model

Each task contains the following fields:

| Field | Description |
|---|---|
| id | Unique task identifier |
| title | Task title |
| description | Task description |
| status | Current task status |
| created_at | Task creation timestamp |

### Example JSON Request

```json
{
  "title": "Complete Backend Assignment",
  "description": "Build a Task Management REST API",
  "status": "pending"
}
```

## Run Automated Tests

Execute the test suite using:

```bash
python -m pytest
```

### Test Results

- Total tests: 15
- Passed: 15
- Failed: 0

All automated tests passed successfully.

## AI Agent Workflow

**AI Coding Agent:** OpenCode

The project was developed through a step-by-step AI-assisted workflow:

1. Generated the initial project structure.
2. Implemented the database layer and data schemas.
3. Developed REST API CRUD endpoints.
4. Reviewed and improved the generated code.
5. Implemented automated tests.
6. Executed tests and verified the backend locally.

## Future Improvements

- JWT-based authentication
- User-specific task management
- Pagination and filtering
- Docker deployment
- Cloud database integration

## Author

**Sai Krishna**

GitHub: [Sai-krishna-sys](https://github.com/Sai-krishna-sys)

## License

This project is intended for educational and learning purposes.