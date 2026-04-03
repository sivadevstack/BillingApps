"""
setup_db.py
─────────────────────────────────────────────
Run this ONCE before starting the API server.
It will:
  1. Create the Users table in PostgreSQL
  2. Insert sample data to test with

Usage:
    python setup_db.py
"""

import bcrypt
from app.database import get_connection


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")


# ─────────────────────────────────────────────
#  STEP 1: CREATE TABLE
# ─────────────────────────────────────────────

def create_users_table():
    conn = get_connection()
    cursor = conn.cursor()

    create_table_query = """
        CREATE TABLE IF NOT EXISTS Users (
            UserId    SERIAL PRIMARY KEY,
            Username  VARCHAR(100) NOT NULL UNIQUE,
            Password  VARCHAR(255) NOT NULL
        );
    """

    cursor.execute(create_table_query)
    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Step 1: Users table created (or already exists)")


# ─────────────────────────────────────────────
#  STEP 2: INSERT SAMPLE DATA
# ─────────────────────────────────────────────

def seed_sample_users():
    sample_users = [
        ("alice",   "alice@123"),
        ("bob",     "bob@456"),
        ("charlie", "charlie@789"),
    ]

    conn = get_connection()
    cursor = conn.cursor()

    inserted = 0
    skipped = 0

    for username, password in sample_users:
        # Skip if username already exists
        cursor.execute("SELECT UserId FROM Users WHERE Username = %s;", (username,))
        if cursor.fetchone():
            print(f"   ⚠️  Skipped '{username}' — already exists")
            skipped += 1
            continue

        cursor.execute(
            "INSERT INTO Users (Username, Password) VALUES (%s, %s);",
            (username, hash_password(password))
        )
        inserted += 1

    conn.commit()
    cursor.close()
    conn.close()
    print(f"✅ Step 2: Sample data seeded — {inserted} inserted, {skipped} skipped")


# ─────────────────────────────────────────────
#  STEP 3: VERIFY
# ─────────────────────────────────────────────

def verify_data():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT UserId, Username FROM Users ORDER BY UserId;")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    print(f"\n✅ Step 3: Verification — {len(rows)} users in database:")
    print(f"   {'UserId':<10} {'Username':<20}")
    print("   " + "-" * 30)
    for row in rows:
        print(f"   {row[0]:<10} {row[1]:<20}")


# ─────────────────────────────────────────────
#  RUN ALL STEPS
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("\n🚀 Setting up database...\n")
    try:
        create_users_table()
        seed_sample_users()
        verify_data()
        print("\n🎉 Database setup complete! Now run: python run.py\n")
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        print("   Check your .env file and make sure PostgreSQL is running.\n")
