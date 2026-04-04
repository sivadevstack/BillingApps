import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()  # Load credentials from .env file

def get_connection():
    """
    Supports both:
    - Local: individual DB_HOST, DB_PORT... from .env
    - Cloud: single DATABASE_URL from Render
    """
    database_url = os.getenv("DATABASE_URL")

    if database_url:
        # Render provides DATABASE_URL — use it directly
        conn = psycopg2.connect(database_url)
    else:
        # Local development — use individual variables
        conn = psycopg2.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=os.getenv("DB_PORT", "5432"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )
    return conn