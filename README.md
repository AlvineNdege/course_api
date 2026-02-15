# Course Enrollment Platform API (FastAPI)

A secure RESTful API built with FastAPI for managing users, courses, and enrollments.

## Features
- JWT Authentication
- Role-Based Access Control (Student/Admin)
- PostgreSQL Database
- SQLAlchemy ORM
- Alembic Migrations
- Automated Tests with Pytest
- Business Rules: capacity, inactive course restriction, duplicate enrollment prevention

---

## Setup Instructions

### 1. Clone and Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create PostgreSQL Database
```sql
CREATE DATABASE course_api;
```

### 3. Create `.env` file
Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Update DATABASE_URL if needed.

---

## Run Migrations

```bash
alembic upgrade head
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

Server will run at:
http://127.0.0.1:8000

Swagger Docs:
http://127.0.0.1:8000/docs

---

## Run Automated Tests

```bash
pytest -v
```

---

## API Overview

### Authentication
- POST `/auth/register`
- POST `/auth/login`

### User
- GET `/users/me`

### Courses
- GET `/courses/`
- GET `/courses/{id}`
- POST `/courses/` (admin only)
- PUT `/courses/{id}` (admin only)

### Enrollments
- POST `/enrollments/{course_id}` (student only)
- DELETE `/enrollments/{course_id}` (student only)

### Admin
- GET `/admin/enrollments`
- GET `/admin/courses/{course_id}/enrollments`
- DELETE `/admin/courses/{course_id}/remove/{user_id}`

---

## Deployment (Cloud)
This project is deployable on:
- Render
- Railway
- Fly.io

Set environment variables:
- DATABASE_URL
- JWT_SECRET

Run command:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```
