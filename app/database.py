import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()  # Load credentials from .env file

def get_connection():
    """
    Returns a new PostgreSQL database connection.
    Credentials are loaded from the .env file.
    """
    try:
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=os.getenv("DB_PORT", "5432"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )
        return conn
    except psycopg2.OperationalError as e:
        print(f"❌ Database connection failed: {e}")
        raise
