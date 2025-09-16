from fastapi import APIRouter, Query, HTTPException
from typing import Optional, List, Dict
from app.models.employee import EmployeeCreate, EmployeeUpdate
from app.services.employee_service import (
    create_employee_service, get_employee_service, update_employee_service,
    delete_employee_service, list_employees_by_department_service,
    get_avg_salary_by_department_service, search_employees_by_skill_service,
    list_employees_paginated
)

router = APIRouter(prefix="/employees", tags=["employees"])
@router.get("/search")
def search_by_skill(skill: str = Query(..., description="Skill to search for in employee's skills array")) -> List[Dict]:
    return search_employees_by_skill_service(skill)


@router.get("/avg-salary", response_model=List[Dict])
def avg_salary():
    return get_avg_salary_by_department_service()

@router.post("")
def create_employee(employee: EmployeeCreate):
    return create_employee_service(employee)

@router.get("/{employee_id}")
def get_employee(employee_id: str):
    return get_employee_service(employee_id)

@router.put("/{employee_id}")
def update_employee(employee_id: str, employee: EmployeeUpdate):
    return update_employee_service(employee_id, employee)

@router.delete("/{employee_id}")
def delete_employee(employee_id: str):
    return delete_employee_service(employee_id)

@router.get("")
def list_employees(
    department: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
) -> List[Dict]:
    if department:
        return list_employees_by_department_service(department)
    return list_employees_paginated(skip, limit)  # Adjust if pagination logic differs