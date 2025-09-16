from fastapi import HTTPException
from app.crud.employee_crud import (
    create_employee, get_employee_by_id, update_employee, delete_employee,
    list_employees_by_department, get_avg_salary_by_department, search_employees_by_skill
)
from app.models.employee import EmployeeCreate, EmployeeUpdate
from app.database import get_employees_collection
from typing import Optional ,List , Dict

employees_collection = get_employees_collection()
def create_employee_service(employee: EmployeeCreate) -> dict:
    if get_employee_by_id(employee.employee_id):
        raise HTTPException(status_code=400, detail="Employee ID already exists")
    employee_data = employee.dict()
    inserted_id = create_employee(employee_data)
    return {"message": "Employee created successfully", "id": inserted_id}

def get_employee_service(employee_id: str) -> dict:
    employee = get_employee_by_id(employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    employee["_id"] = str(employee["_id"])  # Convert ObjectId to str
    return employee

def update_employee_service(employee_id: str, update_data: EmployeeUpdate) -> dict:
    if not get_employee_by_id(employee_id):
        raise HTTPException(status_code=404, detail="Employee not found")
    update_dict = {k: v for k, v in update_data.dict(exclude_unset=True).items()}
    if not update_dict:
        raise HTTPException(status_code=400, detail="No fields provided for update")
    updated = update_employee(employee_id, update_dict)
    if not updated:
        raise HTTPException(status_code=500, detail="Update failed")
    return {"message": "Employee updated successfully"}

def delete_employee_service(employee_id: str) -> dict:
    if not delete_employee(employee_id):
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee deleted successfully"}

def list_employees_by_department_service(department: str) -> list:
    employees = list_employees_by_department(department)
    for emp in employees:
        emp["_id"] = str(emp["_id"])
    return employees

def get_avg_salary_by_department_service() -> List[Dict]:
    pipeline = [
        { "$group": { "_id": "$department", "avg_salary": { "$avg": "$salary" } } }
    ]
    result = list(employees_collection.aggregate(pipeline))
    
    # Transform _id to department field for clean output
    for entry in result:
        entry["department"] = entry.pop("_id")
    
    return result

def search_employees_by_skill_service(skill: str) -> list:
    """
    Service layer to search employees by skill, converting ObjectId to string for JSON compatibility.
    """
    print("DEBUG skill :  ", skill)
    employees = search_employees_by_skill(skill)
    print("employees by skills: ", employees)
    for emp in employees:
        emp["_id"] = str(emp["_id"])
    return employees

# Bonus Challenges Pagination 
def list_employees_paginated(department: Optional[str], skip: int = 0, limit: int = 10) -> list:
    query = {"department": department} if department else {}
    cursor = employees_collection.find(query).skip(skip).limit(limit)
    employees = list(cursor)
    
    for emp in employees:
        emp["_id"] = str(emp["_id"])
    
    return employees


