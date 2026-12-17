# Week 6 – Docker Basics

## Project: Simple FastAPI Application with Docker

### Project Description
This project demonstrates how to containerize a simple Python FastAPI application using Docker and Docker Compose.

### Technologies Used
- Python
- FastAPI
- Uvicorn
- Docker
- Docker Compose

### Project Features
- Created a simple FastAPI application.
- Created a Dockerfile.
- Built a Docker image.
- Ran the application inside a Docker container.
- Used Docker Compose to manage the application.
- Created a .dockerignore file.

### API Endpoints

**Home**
- URL: `/`
- Returns a welcome message.

**About**
- URL: `/about`
- Returns basic project information.

**API Documentation**
- URL: `/docs`

### How to Run the Project

1. Install Docker Desktop.
2. Open the project folder in the terminal.
3. Run:

```bash
docker compose up -d --build
```

4. Open http://localhost:8000
5. View API documentation at http://localhost:8000/docs

### Stop the Application

```bash
docker compose down
```

### Learning Outcomes
- Understanding Docker and containers.
- Creating Docker images.
- Writing a Dockerfile.
- Understanding Docker Compose.
- Running FastAPI inside a Docker container.