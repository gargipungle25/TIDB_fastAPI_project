from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from models import Base, Employee
from schemas import EmployeeCreate

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.get("/employees")
def get_employees():

    db = SessionLocal()

    try:
        data = db.query(Employee).all()

        return [
            {
                "id": emp.id,
                "name": emp.name,
                "department": emp.department
            }
            for emp in data
        ]

    finally:
        db.close()


@app.post("/employees")
def create_employee(employee: EmployeeCreate):

    db = SessionLocal()

    try:

        new_emp = Employee(
            name=employee.name,
            department=employee.department
        )

        db.add(new_emp)
        db.commit()
        db.refresh(new_emp)

        return {
            "message": "Employee Added",
            "id": new_emp.id
        }

    finally:
        db.close()


@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):

    db = SessionLocal()

    try:

        emp = db.query(Employee).filter(
            Employee.id == emp_id
        ).first()

        if not emp:
            return {"message": "Employee not found"}

        db.delete(emp)
        db.commit()

        return {"message": "Deleted"}

    finally:
        db.close()