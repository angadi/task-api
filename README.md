# Task API

A small REST API for a to-do list, built with **Python + FastAPI**. It supports the four CRUD operations (Create, Read, Update, Delete) on tasks, with interactive Swagger UI docs at `/docs`.

Built for the FlyRank Internship, Backend Track, Week 2 (Assignment A1).

> **Storage:** tasks are kept **in memory** (a Python list). There is no database yet, so every restart resets the list to the 3 example tasks.

## Requirements

- Python 3.10 or newer (built and tested with 3.12)

## How to install and run

```bash
git clone https://github.com/angadi/task-api.git
cd task-api
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

Start the server (the one command to run it):

```bash
uvicorn main:app --reload
```

The API is now at **http://localhost:8000**, and the Swagger UI is at **http://localhost:8000/docs**.

## Endpoints

A task looks like this: `{ "id": 1, "title": "Learn HTTP", "done": true }`

| Method | Path | What it does | Success | Errors |
|--------|------|--------------|---------|--------|
| GET | `/` | Describes the API | 200 | – |
| GET | `/health` | Health check, returns `{"status": "ok"}` | 200 | – |
| GET | `/tasks` | Lists all tasks | 200 | – |
| GET | `/tasks/{id}` | Gets one task | 200 | 404 if the id is unknown |
| POST | `/tasks` | Creates a task from `{"title": "..."}` | 201 | 400 if the title is missing or empty |
| PUT | `/tasks/{id}` | Updates `title` and/or `done` | 200 | 400 if the body is invalid or empty, 404 if the id is unknown |
| DELETE | `/tasks/{id}` | Deletes a task (empty response body) | 204 | 404 if the id is unknown |

Every error response is JSON with an `error` message, for example `{"error": "Task 99 not found"}`.

## Example: `curl -i`

```bash
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'
```

```
HTTP/1.1 201 Created
date: Sun, 13 Dec 2026 06:35:35 GMT
server: uvicorn
content-length: 40
content-type: application/json

{"id":4,"title":"Buy milk","done":false}
```

More checks:

```bash
curl -i http://localhost:8000/tasks/99                     # 404 + {"error":"Task 99 not found"}
curl -i -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" -d '{}'              # 400 + error message
curl -i -X PUT http://localhost:8000/tasks/4 \
  -H "Content-Type: application/json" -d '{"done":true}'   # 200 + updated task
curl -i -X DELETE http://localhost:8000/tasks/4            # 204, empty body
```

## Swagger UI

FastAPI generates the interactive docs automatically. Open http://localhost:8000/docs and use **Try it out** to run the full CRUD cycle in the browser.

![Swagger UI](docs/swagger.png)

## What I learned: data lives in memory

When I created a few tasks, restarted the server and called `GET /tasks` again, my new tasks were gone and only the 3 example tasks came back. That happens because the list exists only while the Python process is running, and solving it is the job of a database (Week 3).
