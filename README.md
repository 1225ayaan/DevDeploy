[![DevDeploy CI](https://github.com/1225ayaan/DevDeploy/actions/workflows/ci.yml/badge.svg)](https://github.com/1225ayaan/DevDeploy/actions/workflows/ci.yml)

# DevDeploy – Flask Notes API with PostgreSQL

A containerized Flask REST API for managing notes with PostgreSQL database persistence, Docker Compose, automated testing, and GitHub Actions CI.

## Features

- Flask REST API
- GET / - Welcome message
- GET /health - Application health status
- GET /notes - Retrieve notes from PostgreSQL
- POST /notes - Create notes in PostgreSQL
- Input validation with HTTP 400 responses
- Automatic database table initialization
- Database connection retry mechanism
- PostgreSQL healthcheck
- Docker Compose multi-service setup
- Named volume for persistent database storage
- Environment-based configuration using .env
- Automated tests using pytest
- Code quality checks using Ruff
- GitHub Actions CI pipeline
- Multi-stage Docker build

## Technologies

- Python 3.12
- Flask
- PostgreSQL 16
- Psycopg 3
- Docker
- Docker Compose
- pytest
- Ruff
- GitHub Actions
- Git and GitHub

## Project Structure

    DevDeploy/
    ├── .github/
    │   └── workflows/
    │       └── ci.yml
    ├── tests/
    │   └── test_app.py
    ├── app.py
    ├── requirements.txt
    ├── requirements-dev.txt
    ├── Dockerfile
    ├── docker-compose.yml
    ├── .env.example
    ├── .gitignore
    ├── .dockerignore
    └── README.md

## Prerequisites

- Docker Desktop
- Docker Compose
- Python 3.12
- Git

## Setup

Clone the repository:

    git clone https://github.com/1225ayaan/DevDeploy.git
    cd DevDeploy

Create your environment file:

    cp .env.example .env

Edit .env and configure your PostgreSQL credentials. The password in POSTGRES_PASSWORD must match the password in DATABASE_URL.

Never commit your actual .env file.

## Start the Application

Build and start both services:

    docker compose up --build -d

Check services:

    docker compose ps

View application logs:

    docker compose logs -f app

## API Endpoints

Base URL: http://localhost:8000

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /health | Application health |
| GET | /notes | Retrieve all notes |
| POST | /notes | Create a note |

## Create a Note

    curl -X POST http://localhost:8000/notes -H "Content-Type: application/json" -d '{"content":"My first PostgreSQL note"}'

## Retrieve Notes

    curl http://localhost:8000/notes

## Input Validation

Empty or whitespace-only note content is rejected with HTTP 400.

Example:

    curl -i -X POST http://localhost:8000/notes -H "Content-Type: application/json" -d '{"content":"   "}'

Expected response:

    {"error":"Note content is required."}

## Automated Testing

Install development dependencies:

    python -m pip install -r requirements-dev.txt

Run the test suite:

    python -m pytest -v

The test suite covers:

- Home endpoint
- Health endpoint
- Retrieving notes
- Creating notes
- Rejecting empty, whitespace-only, and missing note content

## Code Quality

Run Ruff lint checks:

    ruff check app.py tests/

## GitHub Actions CI

The GitHub Actions workflow runs automatically on pushes to main and pull requests targeting main.

Pipeline steps:

1. Checkout repository
2. Set up Python 3.12
3. Install project and development dependencies
4. Run Ruff lint checks
5. Run pytest automated tests
6. Build the Docker image

Workflow file:

    .github/workflows/ci.yml

## Multi-Stage Docker Build

The Dockerfile uses two stages:

- Builder stage: Installs application dependencies into a separate target directory.
- Runtime stage: Copies only the installed application dependencies and application code.

This keeps build-stage tools out of the final runtime image.

### Image Size Comparison

Measured locally using Docker Desktop:

| Image | Disk Usage | Content Size |
|---|---:|---:|
| Original single-stage | 219 MB | 53.2 MB |
| Optimized multi-stage | 200 MB | 48.3 MB |

The optimized multi-stage image reduced disk usage by approximately 19 MB (8.7%).

## Database Persistence

PostgreSQL data is stored in the named Docker volume postgres_data.

Stop containers without deleting database data:

    docker compose down

Start services again:

    docker compose up -d

Verify saved notes:

    curl http://localhost:8000/notes

Important: docker compose down -v deletes the named volume and its database data.

## Docker Compose Services

### App Service

- Builds the Flask application using the multi-stage Dockerfile.
- Exposes port 8000.
- Reads DATABASE_URL from environment variables.
- Connects to PostgreSQL using the service hostname db.

### Database Service

- Uses the official PostgreSQL 16 Alpine image.
- Creates the configured database and user.
- Includes a PostgreSQL healthcheck.
- Stores data in the postgres_data named volume.

## Stop the Application

    docker compose down

## GitHub Repository

https://github.com/1225ayaan/DevDeploy

---

SkillMe DevOps Internship – Week 1, Week 2 and Week 3
