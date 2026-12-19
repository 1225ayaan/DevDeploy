# DevDeploy – Flask Notes API with PostgreSQL

A containerized Flask REST API for managing notes with PostgreSQL database persistence using Docker Compose.

## Features

- Flask REST API
- GET / - Welcome message
- GET /health - Application health status
- GET /notes - Retrieve notes from PostgreSQL
- POST /notes - Create notes in PostgreSQL
- Automatic database table initialization
- Database connection retry mechanism
- PostgreSQL healthcheck
- Docker Compose multi-service setup
- Named volume for persistent database storage
- Environment-based configuration using .env

## Technologies

- Python
- Flask
- PostgreSQL 16
- Psycopg 3
- Docker
- Docker Compose
- Git and GitHub

## Project Structure

    DevDeploy/
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── docker-compose.yml
    ├── .env.example
    ├── .gitignore
    ├── .dockerignore
    └── README.md

## Prerequisites

- Docker Desktop
- Docker Compose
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

- Builds the Flask application using the Dockerfile.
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

SkillMe DevOps Internship – Week 1 and Week 2
