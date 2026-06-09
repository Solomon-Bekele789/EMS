from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import auth, employees, departments, attendance, leave, dashboard

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Employee Management System API",
    description="Complete EMS backend built with FastAPI",
    version="1.0"
)

# CORS — allows React frontend to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all routers
app.include_router(auth.router)
app.include_router(employees.router)
app.include_router(departments.router)
app.include_router(attendance.router)
app.include_router(leave.router)
app.include_router(dashboard.router)

@app.get("/")
def home():
    return {
        "message": "EMS API 🚀",
        "docs": "Visit /docs",
        "version": "1.0",
        "modules": [
            "Authentication",
            "Employees",
            "Departments",
            "Attendance",
            "Leave Management",
            "Dashboard"
        ]
    }