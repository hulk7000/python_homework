
import sqlite3
import os

DATABASE_NAME = "contacts.db"
USER_DATABASE_FOLDER = "user_databases"


# Connect to the main database (user accounts)
def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


# Get the private database belonging to one user
def get_user_connection(user_id):

    user_id = int(user_id)

    os.makedirs(USER_DATABASE_FOLDER, exist_ok=True)

    database_path = os.path.join(
        USER_DATABASE_FOLDER,
        f"user_{user_id}.db"
    )

    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row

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

    return connection


# Initialize the main database
def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    # Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL COLLATE NOCASE UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user'
        )
    """)

    # Track migration of old shared contacts
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS database_migrations (
            migration_name TEXT PRIMARY KEY
        )
    """)

    connection.commit()
    connection.close()

    os.makedirs(USER_DATABASE_FOLDER, exist_ok=True)

    migrate_existing_contacts()

    print("Database initialized successfully!")


# Copy old shared contacts into the original admin account
def migrate_existing_contacts():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id FROM users
        WHERE role = 'admin'
        ORDER BY id
        LIMIT 1
    """)

    admin = cursor.fetchone()

    if admin is None:
        connection.close()
        return

    cursor.execute("""
        SELECT migration_name
        FROM database_migrations
        WHERE migration_name = ?
    """, ("private_contacts_migration",))

    already_migrated = cursor.fetchone()

    if already_migrated:
        connection.close()
        return

    # Check whether the old contacts table exists
    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type = 'table' AND name = 'contacts'
    """)

    table_exists = cursor.fetchone()

    if table_exists:

        cursor.execute("""
            SELECT id, name, address, phone_number
            FROM contacts
            ORDER BY id
        """)

        old_contacts = cursor.fetchall()

    else:
        old_contacts = []

    user_connection = get_user_connection(admin["id"])

    try:
        user_cursor = user_connection.cursor()

        for contact in old_contacts:

            user_cursor.execute("""
                INSERT OR IGNORE INTO contacts
                (id, name, address, phone_number)
                VALUES (?, ?, ?, ?)
            """, (
                contact["id"],
                contact["name"],
                contact["address"],
                contact["phone_number"]
            ))

        user_connection.commit()

        cursor.execute("""
            INSERT INTO database_migrations (migration_name)
            VALUES (?)
        """, ("private_contacts_migration",))

        connection.commit()

        print("Existing contacts migrated to admin account.")

    except Exception:
        user_connection.rollback()
        raise

    finally:
        user_connection.close()
        connection.close()


# Create a new user account
def create_user(username, password_hash, role="user"):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO users (username, password, role)
            VALUES (?, ?, ?)
        """, (username, password_hash, role))

        connection.commit()

        user_id = cursor.lastrowid

        # Create the user's private database
        user_connection = get_user_connection(user_id)
        user_connection.close()

        # Migrate old contacts if this is the first admin
        if role == "admin":
            migrate_existing_contacts()

        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


# Get user by username
def get_user_by_username(username):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM users
        WHERE username = ?
    """, (username,))

    user = cursor.fetchone()
    connection.close()

    return user


# Get user by ID
def get_user_by_id(user_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM users
        WHERE id = ?
    """, (user_id,))

    user = cursor.fetchone()
    connection.close()

    return user


# Get all user accounts
def get_all_users():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, username, role
        FROM users
        ORDER BY id
    """)

    users = cursor.fetchall()
    connection.close()

    return users
