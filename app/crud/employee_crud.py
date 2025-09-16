from bson import ObjectId
from app.database import get_employees_collection
from app.models.employee import Employee
employees = get_employees_collection()
def create_employee(employee_data: dict) -> str:
    result = employees.insert_one(employee_data)
    return str(result.inserted_id)

def get_employee_by_id(employee_id: str) -> dict:
    return employees.find_one({"employee_id": employee_id})

def update_employee(employee_id: str, update_data: dict) -> bool:
    result = employees.update_one(
        {"employee_id": employee_id},
        {"$set": update_data}
    )
    return result.modified_count > 0

def delete_employee(employee_id: str) -> bool:
    result = employees.delete_one({"employee_id": employee_id})
    return result.deleted_count > 0

def list_employees_by_department(department: str) -> list:
    cursor = employees.find({"department": department}).sort("joining_date", -1)
    return list(cursor)

def get_avg_salary_by_department() -> list:
    pipeline = [
        {"$group": {"_id": "$department", "avg_salary": {"$avg": "$salary"}}},
        {"$project": {"department": "$_id", "avg_salary": {"$round": ["$avg_salary", 2]}, "_id": 0}}
    ]
    return list(employees.aggregate(pipeline))

def search_employees_by_skill(skill: str) -> list:
    """
    Search for employees who have the given skill in their skills array.
    Returns a list of matching employee documents.
    """
    cursor = employees.find({"skills": skill})
    return list(cursor)