from fastapi import FastAPI
from app.routers import auth, users, courses, enrollments, admin

app = FastAPI(title="Course Enrollment API")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(courses.router)
app.include_router(enrollments.router)
app.include_router(admin.router)


@app.get("/")
def root():
    return {"message": "Course Enrollment API running"}
