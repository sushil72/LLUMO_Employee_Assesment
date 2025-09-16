# Employee Assessment API

A FastAPI-based RESTful API for managing employee assessments.

## Features

- CRUD operations for employee management
- MongoDB integration for data persistence
- FastAPI for high-performance API endpoints
- Modular architecture with separation of concerns

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
- Copy `.env.example` to `.env`
- Update the variables as needed

3. Start the server:
```bash
uvicorn app.main:app --reload
```

## Project Structure

```
employee-assessment/
├── app/                    # Application package
│   ├── models/            # Pydantic models
│   ├── crud/              # Database operations
│   ├── routes/            # API endpoints
│   ├── services/          # Business logic
│   └── database.py        # Database connection
├── tests/                 # Unit tests
└── requirements.txt       # Project dependencies
```

## API Documentation

Once the server is running, visit:
- Swagger UI:http://localhost:8000/docs 
- ReDoc: http://localhost:8000/redoc