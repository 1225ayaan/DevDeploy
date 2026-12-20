[![DevDeploy CI](https://github.com/1225ayaan/DevDeploy/actions/workflows/ci.yml/badge.svg)](https://github.com/1225ayaan/DevDeploy/actions/workflows/ci.yml)

# DevDeploy – Flask Notes API with PostgreSQL

A containerized Flask REST API for managing notes with PostgreSQL database persistence, Docker Compose, automated testing, GitHub Actions CI, and automatic cloud deployment to Render.

## Live Deployment

**Live Application:** https://devdeploy-uwgj.onrender.com

**Health Check:** https://devdeploy-uwgj.onrender.com/health

**Notes API:** https://devdeploy-uwgj.onrender.com/notes

The application is deployed on Render and uses Neon PostgreSQL as its managed database.

Note: Render Free services may spin down after inactivity, so the first request can take longer.

## Features

- Flask REST API
- GET / - Welcome message
- GET /health - Database connectivity health check
- GET /notes - Retrieve notes from PostgreSQL
- POST /notes - Create notes in PostgreSQL
- Input validation with HTTP 400 responses
- Database connection retry mechanism
- Automatic database table initialization
- PostgreSQL healthcheck
- Docker Compose multi-service setup
- Named volume for persistent local database storage
- Environment-based configuration using .env
- Request logging with method, path, status, and duration
- Production server using Gunicorn
- Multi-stage Docker build
- Automated tests using pytest
- Code quality checks using Ruff
- GitHub Actions CI pipeline
- Automatic Render deployment after successful CI on main

## Technologies

- Python 3.12
- Flask
- PostgreSQL 16
- Neon PostgreSQL
- Psycopg 3
- Docker
- Docker Compose
- Gunicorn
- pytest
- Ruff
- GitHub Actions
- Render
- Git and GitHub

## Project Structure

```text
DevDeploy/
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── deploy.yml
├── tests/
│   └── test_app.py
├── app.py
├── wsgi.py
├── requirements.txt
├── requirements-dev.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── .gitignore
├── .dockerignore
└── README.md
```

## Prerequisites

- Docker Desktop
- Docker Compose
- Python 3.12
- Git

## Local Setup

Clone the repository:

```bash
git clone https://github.com/1225ayaan/DevDeploy.git
cd DevDeploy
```

Create your environment file:

```bash
cp .env.example .env
```

Edit `.env` and configure your PostgreSQL credentials.

The password in POSTGRES_PASSWORD must match the password in DATABASE_URL.

Never commit your actual `.env` file or expose database credentials.

## Start the Application

Build and start both services:

```bash
docker compose up --build -d
```

Check services:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f app
```

## API Endpoints

### Local API

Base URL: `http://localhost:8000`

### Live API

Base URL: `https://devdeploy-uwgj.onrender.com`

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /health | Database connectivity check |
| GET | /notes | Retrieve all notes |
| POST | /notes | Create a note |

## Create a Note

```bash
curl -X POST http://localhost:8000/notes \
  -H "Content-Type: application/json" \
  -d '{"content":"My first PostgreSQL note"}'
```

## Retrieve Notes

```bash
curl http://localhost:8000/notes
```

## Health Check

The `/health` endpoint executes a database query to verify PostgreSQL connectivity.

Successful response:

```json
{
  "database": "connected",
  "status": "ok"
}
```

If the database is unavailable, the endpoint returns HTTP 503.

## Request Logging

The application logs:

- HTTP method
- Request path
- Response status code
- Request duration in milliseconds

These logs help monitor application requests and troubleshoot issues.

## Input Validation

Empty or whitespace-only note content is rejected with HTTP 400.

Example:

```bash
curl -i -X POST http://localhost:8000/notes \
  -H "Content-Type: application/json" \
  -d '{"content":"   "}'
```

Expected response:

```json
{
  "error": "Note content is required."
}
```

## Automated Testing

Install development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Run the test suite:

```bash
python -m pytest -v
```

The test suite covers:

- Home endpoint
- Health endpoint
- Database connectivity checks
- Retrieving notes
- Creating notes
- Rejecting invalid note content

## Code Quality

Run Ruff lint checks:

```bash
ruff check app.py tests/
```

## GitHub Actions CI

The GitHub Actions CI workflow runs automatically on pushes to main and pull requests targeting main.

Pipeline steps:

1. Checkout repository
2. Set up Python 3.12
3. Install project and development dependencies
4. Run Ruff lint checks
5. Run pytest automated tests
6. Build the Docker image

Workflow file:

```text
.github/workflows/ci.yml
```

## Automatic Cloud Deployment

Render deployment is triggered through a GitHub Actions workflow after the `DevDeploy CI` workflow completes successfully on the main branch.

Deployment flow:

```mermaid
flowchart TD
    A[Code Push to Main] --> B[GitHub Actions CI]
    B --> C[Ruff Lint]
    C --> D[Pytest]
    D --> E[Docker Build]
    E --> F{CI Successful?}
    F -->|Yes| G[Deploy to Render]
    F -->|No| H[Deployment Skipped]
    G --> I[Live Render Application]
    I --> J[Neon PostgreSQL]
```

The deployment workflow uses a GitHub repository secret named:

```text
RENDER_DEPLOY_HOOK
```

The Render Deploy Hook URL is stored as a GitHub secret and is not committed to the repository.

Workflow file:

```text
.github/workflows/deploy.yml
```

## Cloud Configuration

### Render

- Service type: Web Service
- Runtime: Docker
- Deployment branch: main
- Health Check Path: `/health`

### Neon PostgreSQL

The application uses a managed PostgreSQL database hosted on Neon.

Configure the following environment variable in the Render dashboard:

```text
DATABASE_URL
```

Set its value to your Neon PostgreSQL connection string.

Never add the actual connection string or password to GitHub.

## Multi-Stage Docker Build

The Dockerfile uses two stages:

- Builder stage: Installs application dependencies into a separate target directory.
- Runtime stage: Copies installed dependencies and application code into the production image.

Gunicorn is used as the production application server.

This keeps build-stage tools out of the final runtime image.

### Image Size Comparison

Measured locally using Docker Desktop:

| Image | Disk Usage | Content Size |
|---|---:|---:|
| Original single-stage | 219 MB | 53.2 MB |
| Optimized multi-stage | 200 MB | 48.3 MB |

The optimized multi-stage image reduced disk usage by approximately 19 MB (8.7%).

## Database Persistence

PostgreSQL data is stored in the named Docker volume `postgres_data`.

Stop containers without deleting database data:

```bash
docker compose down
```

Start services again:

```bash
docker compose up -d
```

Verify saved notes:

```bash
curl http://localhost:8000/notes
```

Important: `docker compose down -v` deletes the named volume and its database data.

## Docker Compose Services

### App Service

- Builds the Flask application using the multi-stage Dockerfile.
- Exposes port 8000.
- Reads DATABASE_URL from environment variables.
- Connects to PostgreSQL using the service hostname `db`.

### Database Service

- Uses the official PostgreSQL 16 Alpine image.
- Creates the configured database and user.
- Includes a PostgreSQL healthcheck.
- Stores data in the `postgres_data` named volume.

## Stop the Application

```bash
docker compose down
```

## GitHub Repository

https://github.com/1225ayaan/DevDeploy

---

SkillMe DevOps Internship – Week 1, Week 2, Week 3 and Week 4
