
import sqlite3


DATABASE_NAME = "contacts.db"


# Connect to SQLite database
def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    return connection


# Initialize database and create contacts table
def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            address TEXT NOT NULL,
            phone_number TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")
