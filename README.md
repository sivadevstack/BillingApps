# 🐘 My Web App — FastAPI + PostgreSQL

A complete local REST API for User Management built with **FastAPI**, **PostgreSQL**, and **Python**.

---

## 📁 Project Structure

```
my_web_app/
│
├── app/
│   ├── __init__.py          # App package
│   ├── database.py          # PostgreSQL connection
│   ├── models.py            # Pydantic request/response models
│   └── routes/
│       ├── __init__.py
│       └── users.py         # All User CRUD API endpoints
│
├── .env                     # ⚠️  DB credentials (never commit!)
├── .gitignore               # Ignores .env and cache files
├── requirements.txt         # Python dependencies
├── setup_db.py              # Creates table + seeds sample data
├── run.py                   # Starts the API server
└── README.md                # This file
```

---

## ⚙️ Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Database Credentials
Edit `.env` with your PostgreSQL credentials:
```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=mywebapp
DB_USER=myuser
DB_PASSWORD=mypassword
```

### 3. Setup Database (Run Once)
```bash
python setup_db.py
```
This will:
- Create the `Users` table
- Insert 3 sample users (alice, bob, charlie)
- Verify the data

### 4. Start the API Server
```bash
python run.py
```

### 5. Open Swagger UI
Visit in your browser:
```
http://localhost:8000/docs
```

---

## 📋 API Endpoints

| Method   | Endpoint                   | Description            |
|----------|----------------------------|------------------------|
| GET      | `/`                        | Health check           |
| GET      | `/health`                  | Health status          |
| GET      | `/api/v1/users`            | Get all users          |
| GET      | `/api/v1/users/{id}`       | Get user by ID         |
| POST     | `/api/v1/users`            | Create new user        |
| PUT      | `/api/v1/users/{id}`       | Update user            |
| DELETE   | `/api/v1/users/{id}`       | Delete user            |
| POST     | `/api/v1/users/login`      | Login / verify user    |

---

## 🧪 Test with PowerShell / curl

```powershell
# Get all users
curl http://localhost:8000/api/v1/users

# Get user by ID
curl http://localhost:8000/api/v1/users/1

# Create a user
curl -X POST http://localhost:8000/api/v1/users `
     -H "Content-Type: application/json" `
     -d '{"username": "john", "password": "john@123"}'

# Update a user
curl -X PUT http://localhost:8000/api/v1/users/1 `
     -H "Content-Type: application/json" `
     -d '{"username": "john_updated"}'

# Delete a user
curl -X DELETE http://localhost:8000/api/v1/users/1

# Login
curl -X POST http://localhost:8000/api/v1/users/login `
     -H "Content-Type: application/json" `
     -d '{"username": "alice", "password": "alice@123"}'
```

---

## 🔐 Security Features

- Passwords are hashed using **bcrypt** (never stored as plain text)
- SQL injection protected via **parameterized queries** (`%s` placeholders)
- Credentials stored in **`.env`** file, not in source code
- **CORS middleware** enabled for frontend integration

---

## 🧩 Sample Data (seeded by setup_db.py)

| Username | Password   |
|----------|------------|
| alice    | alice@123  |
| bob      | bob@456    |
| charlie  | charlie@789|
