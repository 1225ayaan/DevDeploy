# DevDeploy - Flask Notes App

A simple Flask Notes application packaged and deployed using Docker.

## Features
- GET / - Welcome message
- GET /notes - Returns notes stored in memory
- GET /health - Application health status

## Technologies Used
- Python
- Flask
- Docker
- Git and GitHub

## Build Docker Image
docker build -t devdeploy .

## Run Docker Container
docker run -d --name devdeploy-app -p 8000:8000 devdeploy

## Access Application
- http://localhost:8000/
- http://localhost:8000/notes
- http://localhost:8000/health

## View Logs
docker logs devdeploy-app

## Stop and Remove Container
docker stop devdeploy-app
docker rm devdeploy-app
