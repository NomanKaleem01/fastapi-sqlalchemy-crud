# FastAPI User Management System

A simple REST API built with FastAPI for managing users with CRUD operations.

## Features

- ✅ Create, Read, Update, Delete users
- ✅ SQLAlchemy ORM integration (PostgreSQL)
- ✅ Pydantic data validation
- ✅ Automatic API documentation

## Tech Stack

- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **Pydantic** - Data validation
- **Python 3.7+**

## Installation

1. **Clone and setup**
   ```bash
   git clone <your-repo-url>
   cd fastapi
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # macOS/Linux
   pip install fastapi uvicorn sqlalchemy
   ```

2. **Configure database**:
   ```bash
   # Copy example config
   cp config.example.py config.py
   
   # Edit config.py with your database settings
   # Or create .env file with DATABASE_URL
   ```

3. **Run the application**

   uvicorn app.main:app --reload


4. **Access the API**
   - API: http://localhost:8000
   - Docs: http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/create_user` | Create new user |
| GET | `/users` | Get all users |
| GET | `/user/{user_id}` | Get user by ID |
| PUT | `/update_user/{user_id}` | Update user |
| DELETE | `/delete_user/{user_id}` | Delete user |


## Project Structure

```
fastapi/
├── app/
│   ├── main.py      # FastAPI routes
│   ├── model.py     # Database models
│   ├── schema.py    # Pydantic schemas
│   └── database.py  # Database config
├── config.py        # Configuration
└── README.md
