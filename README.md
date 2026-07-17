# DevHub

A backend REST API built with **FastAPI** for managing developer profiles, projects, and skills. DevHub provides secure JWT authentication, Role-Based Access Control (RBAC), PostgreSQL integration, Docker support, and RESTful APIs for developer portfolio management.

---

## Features

- JWT Authentication
- Role-Based Access Control (RBAC)
- User Registration & Login
- Developer Profile Management
- Project Management
- Skill Management
- File Upload Support
- PostgreSQL Database
- Alembic Database Migrations
- Docker & Docker Compose
- Logging and Custom Exception Handling
- Interactive Swagger API Documentation

---

## Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migration | Alembic |
| Authentication | JWT |
| Containerization | Docker & Docker Compose |
| Server | Uvicorn |

---

## Project Structure

```text
DevHub
│
├── alembic/
├── app/
│   ├── routers/
│   ├── database.py
│   ├── exception.py
│   ├── logger.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   └── utils.py
│
├── uploads/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .env.example
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/VishalSharma1909/DevHub.git
```

```bash
cd DevHub
```

---

### Create Virtual Environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Configure Environment Variables

Create a `.env` file using `.env.example`.

Example

```env
DATABASE_URL=
SECRET_KEY=
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

---

### Run the Server

```bash
uvicorn app.main:app --reload
```

Application

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## Running with Docker

Build

```bash
docker compose build
```

Start

```bash
docker compose up
```

Stop

```bash
docker compose down
```

---

## Future Improvements

- Search
- Pagination
- Refresh Token Authentication
- Email Verification
- Password Reset
- CI/CD Pipeline

---
## Future Improvements

- Search
- Pagination
- Refresh Token Authentication
- Email Verification
- Password Reset
- CI/CD Pipeline

---

## Screenshots

### Swagger UI

![Swagger UI](screenshots/swagger.png)

### Docker Containers

![Docker Containers](screenshots/docker.png)

### Project Structure

![Project Structure](screenshots/project.png)

---
## Author

**Vishal Sharma**

GitHub

https://github.com/VishalSharma1909