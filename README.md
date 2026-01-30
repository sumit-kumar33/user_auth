# User Authentication API

A basic user authentication system using FastAPI, PostgreSQL, and JWT tokens.

## Features

- User registration with email validation
- User login with JWT token generation
- Password hashing with bcrypt
- PostgreSQL database integration
- SQLAlchemy ORM
- JWT token-based authentication

## Project Structure

```
app/
├── __init__.py
├── config.py           # Configuration settings
├── database.py         # Database connection and session
├── models.py           # SQLAlchemy models
├── schemas.py          # Pydantic schemas
├── security.py         # Password hashing and JWT token handling
├── crud.py            # Database operations
├── routes.py          # API routes
└── main.py            # FastAPI app instance
```

## Prerequisites

- Python 3.8+
- PostgreSQL 10+

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   ```
   Edit `.env` with your PostgreSQL credentials

5. Create the database:
   ```bash
   createdb user_auth_db
   ```

## Running the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Register a new user
```
POST /auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "username": "username",
  "password": "securepassword"
}
```

### Login
```
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword"
}
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

### Get current user
```
GET /auth/me
Authorization: Bearer <access_token>
```

## Database Schema

### users table
- `id` - Primary key
- `email` - User email (unique)
- `username` - Username (unique)
- `hashed_password` - Bcrypt hashed password
- `created_at` - Account creation timestamp
- `updated_at` - Last update timestamp

## Security Features

- Passwords are hashed using bcrypt
- JWT tokens are used for authentication
- Token expiration set to 30 minutes (configurable)
- Email validation with pydantic
