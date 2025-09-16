from pymongo import MongoClient
from app.config import settings

client = MongoClient(settings.mongo_uri)  # Correct attribute name
db = client[settings.database_name]

def get_employees_collection():
    return db.employees
