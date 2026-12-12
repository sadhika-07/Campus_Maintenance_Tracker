
import os
import mysql.connector
from dotenv import load_dotenv

# Load environment variables from root .env
load_dotenv()


def get_db_connection():
    """Create and return a MySQL database connection."""

    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("Sadhika@07"),
            database=os.getenv("DB_NAME", "campus_maintenance")
        )

        return connection

    except mysql.connector.Error as error:
        print(f"Database connection failed: {error}")
        raise