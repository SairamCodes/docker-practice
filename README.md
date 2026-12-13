# Task Manager API

A beginner-friendly Task Manager REST API built with **Python** and **FastAPI**. This project is designed as a clean backend foundation for learning Git, GitHub, Docker, Docker Compose, port mapping, environment variables, and Docker volumes.

## Technologies Used

- **Python** – Programming language
- **FastAPI** – Web framework for building REST APIs
- **SQLite** – Lightweight file-based database (stored in `data/tasks.db`)
- **SQLAlchemy ORM** – Database toolkit and Object Relational Mapper
- **Pydantic** – Data validation and serialization
- **Uvicorn** – ASGI server to run the FastAPI application

## Project Structure

```text
docker-practice/
├── app/
│   ├── __init__.py      # Package marker
│   ├── main.py          # FastAPI app and REST API endpoints
│   ├── database.py      # Database engine, session, and environment config
│   ├── models.py        # SQLAlchemy ORM models
│   └── schemas.py       # Pydantic request/response schemas
├── requirements.txt     # Python dependencies
├── .gitignore           # Files and folders excluded from Git
└── README.md            # Project documentation
```

## Installation

1. **Create and activate a virtual environment** (recommended):

   On Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   On macOS / Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

## Running Locally

Start the FastAPI development server with Uvicorn:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

When the application starts, it automatically creates the `data/` directory and initializes `data/tasks.db` with the `tasks` table.

- **API Base URL**: `http://127.0.0.1:8000`
- **Interactive Swagger Docs**: `http://127.0.0.1:8000/docs`
- **Alternative ReDoc**: `http://127.0.0.1:8000/redoc`

### Environment Variables

You can customize the application using environment variables:

| Variable | Default | Description |
| --- | --- | --- |
| `DATABASE_URL` | `sqlite:///./data/tasks.db` | SQLAlchemy database connection string |
| `APP_NAME` | `Task Manager API` | Application title shown in `/` and docs |
| `APP_VERSION` | `1.0.0` | Application version |

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Welcome message and API status |
| `GET` | `/tasks` | Retrieve all tasks |
| `GET` | `/tasks/{task_id}` | Retrieve a specific task by ID |
| `POST` | `/tasks` | Create a new task |
| `PUT` | `/tasks/{task_id}` | Update an existing task |
| `DELETE` | `/tasks/{task_id}` | Delete a task |

## Example API Requests

### 1. Check API Status (`GET /`)

```bash
curl http://127.0.0.1:8000/
```

### 2. Create a Task (`POST /tasks`)

```bash
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Docker", "description": "Write a Dockerfile for FastAPI", "completed": false}'
```

### 3. Get All Tasks (`GET /tasks`)

```bash
curl http://127.0.0.1:8000/tasks
```

### 4. Get a Specific Task (`GET /tasks/{task_id}`)

```bash
curl http://127.0.0.1:8000/tasks/1
```

### 5. Update a Task (`PUT /tasks/{task_id}`)

```bash
curl -X PUT http://127.0.0.1:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### 6. Delete a Task (`DELETE /tasks/{task_id}`)

```bash
curl -X DELETE http://127.0.0.1:8000/tasks/1
```
