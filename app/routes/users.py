from fastapi import APIRouter, HTTPException
from app.database import get_connection
from app.models import UserCreate, UserUpdate, UserResponse, MessageResponse
from typing import List
import bcrypt

router = APIRouter()


# ─────────────────────────────────────────────
#  PASSWORD HELPERS
# ─────────────────────────────────────────────

def hash_password(password: str) -> str:
    """Hash a plain password using bcrypt."""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")

def verify_password(plain: str, hashed: str) -> bool:
    """Verify a plain password against its hashed version."""
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))


# ─────────────────────────────────────────────
#  GET ALL USERS
# ─────────────────────────────────────────────

@router.get("/users", response_model=List[UserResponse], summary="Get all users")
def get_all_users():
    """Returns a list of all users (excludes passwords)."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT UserId, Username FROM Users ORDER BY UserId;")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return [{"userid": row[0], "username": row[1]} for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


# ─────────────────────────────────────────────
#  GET USER BY ID
# ─────────────────────────────────────────────

@router.get("/users/{user_id}", response_model=UserResponse, summary="Get user by ID")
def get_user(user_id: int):
    """Returns a single user by their ID."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT UserId, Username FROM Users WHERE UserId = %s;",
            (user_id,)
        )
        row = cursor.fetchone()
        cursor.close()
        conn.close()

        if row is None:
            raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found")

        return {"userid": row[0], "username": row[1]}

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


# ─────────────────────────────────────────────
#  CREATE NEW USER
# ─────────────────────────────────────────────

@router.post("/users", response_model=UserResponse, status_code=201, summary="Create a new user")
def create_user(user: UserCreate):
    """Creates a new user with a hashed password."""
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Check if username already exists
        cursor.execute("SELECT UserId FROM Users WHERE Username = %s;", (user.username,))
        if cursor.fetchone():
            raise HTTPException(status_code=409, detail=f"Username '{user.username}' already exists")

        # Insert new user with hashed password
        cursor.execute(
            "INSERT INTO Users (Username, Password) VALUES (%s, %s) RETURNING UserId;",
            (user.username, hash_password(user.password))
        )
        user_id = cursor.fetchone()[0]
        conn.commit()
        cursor.close()
        conn.close()

        return {"userid": user_id, "username": user.username}

    except HTTPException:
        raise
    except Exception as e:
        if conn:
            conn.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


# ─────────────────────────────────────────────
#  UPDATE USER
# ─────────────────────────────────────────────

@router.put("/users/{user_id}", response_model=UserResponse, summary="Update a user")
def update_user(user_id: int, user: UserUpdate):
    """Updates a user's username and/or password."""
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Check user exists
        cursor.execute("SELECT UserId, Username FROM Users WHERE UserId = %s;", (user_id,))
        existing = cursor.fetchone()
        if not existing:
            raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found")

        # Build dynamic update query
        updates = []
        values = []

        if user.username:
            updates.append("Username = %s")
            values.append(user.username)

        if user.password:
            updates.append("Password = %s")
            values.append(hash_password(user.password))

        if not updates:
            raise HTTPException(status_code=400, detail="No fields provided to update")

        values.append(user_id)
        query = f"UPDATE Users SET {', '.join(updates)} WHERE UserId = %s RETURNING UserId, Username;"
        cursor.execute(query, values)
        updated = cursor.fetchone()
        conn.commit()
        cursor.close()
        conn.close()

        return {"userid": updated[0], "username": updated[1]}

    except HTTPException:
        raise
    except Exception as e:
        if conn:
            conn.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


# ─────────────────────────────────────────────
#  DELETE USER
# ─────────────────────────────────────────────

@router.delete("/users/{user_id}", response_model=MessageResponse, summary="Delete a user")
def delete_user(user_id: int):
    """Deletes a user by their ID."""
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM Users WHERE UserId = %s RETURNING UserId;",
            (user_id,)
        )
        deleted = cursor.fetchone()
        conn.commit()
        cursor.close()
        conn.close()

        if not deleted:
            raise HTTPException(status_code=404, detail=f"User with ID {user_id} not found")

        return {"message": f"✅ User {user_id} deleted successfully"}

    except HTTPException:
        raise
    except Exception as e:
        if conn:
            conn.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


# ─────────────────────────────────────────────
#  LOGIN  (verify credentials)
# ─────────────────────────────────────────────

@router.post("/users/login", response_model=MessageResponse, summary="Login user")
def login_user(user: UserCreate):
    """Verifies username and password."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT UserId, Password FROM Users WHERE Username = %s;",
            (user.username,)
        )
        row = cursor.fetchone()
        cursor.close()
        conn.close()

        if row is None or not verify_password(user.password, row[1]):
            raise HTTPException(status_code=401, detail="Invalid username or password")

        return {"message": f"✅ Welcome back, {user.username}!"}

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
