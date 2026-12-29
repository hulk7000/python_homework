
import sqlite3
import os

DATABASE_NAME = "contacts.db"
USER_DATABASE_FOLDER = "user_databases"


# =====================================
# DATABASE CONNECTION
# =====================================

def get_connection():

    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# =====================================
# INITIALIZE DATABASE
# =====================================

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

    # Contacts table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner TEXT NOT NULL COLLATE NOCASE,
            name TEXT NOT NULL,
            address TEXT NOT NULL,
            phone_number TEXT NOT NULL,

            FOREIGN KEY (owner)
            REFERENCES users(username)
            ON UPDATE CASCADE
            ON DELETE CASCADE
        )
    """)

    # Check existing contacts columns
    cursor.execute("PRAGMA table_info(contacts)")

    columns = [
        row["name"]
        for row in cursor.fetchall()
    ]

    # Add owner column if missing
    if "owner" not in columns:

        cursor.execute("""
            ALTER TABLE contacts
            ADD COLUMN owner TEXT
        """)

        print("Owner column added successfully!")

    # Index for faster owner searches
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_contacts_owner
        ON contacts(owner)
    """)

    # Migration tracking table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS migrated_databases (
            database_name TEXT PRIMARY KEY
        )
    """)

    connection.commit()

    # Migrate old private databases
    migrate_user_contacts(connection)

    # Assign original NULL contacts to admin
    assign_original_contacts_to_admin(connection)

    connection.close()

    print("Database initialized successfully!")


# =====================================
# MIGRATE OLD USER DATABASES
# =====================================

def migrate_user_contacts(connection):

    if not os.path.exists(USER_DATABASE_FOLDER):

        print("No old user databases found.")
        return

    cursor = connection.cursor()

    for filename in os.listdir(USER_DATABASE_FOLDER):

        if not filename.startswith("user_"):
            continue

        if not filename.endswith(".db"):
            continue

        # Extract user ID
        try:

            user_id = int(filename[5:-3])

        except ValueError:

            continue

        # Find corresponding username
        cursor.execute("""
            SELECT username
            FROM users
            WHERE id = ?
        """, (user_id,))

        user = cursor.fetchone()

        if user is None:

            print(f"No user found for {filename}. Skipping.")
            continue

        # Check migration status
        cursor.execute("""
            SELECT database_name
            FROM migrated_databases
            WHERE database_name = ?
        """, (filename,))

        if cursor.fetchone():

            print(f"{filename} already migrated.")
            continue

        database_path = os.path.join(
            USER_DATABASE_FOLDER,
            filename
        )

        old_connection = sqlite3.connect(database_path)
        old_connection.row_factory = sqlite3.Row

        try:

            old_cursor = old_connection.cursor()

            # Check contacts table exists
            old_cursor.execute("""
                SELECT name
                FROM sqlite_master
                WHERE type = 'table'
                AND name = 'contacts'
            """)

            if old_cursor.fetchone() is None:

                old_contacts = []

            else:

                old_cursor.execute("""
                    SELECT id, name, address, phone_number
                    FROM contacts
                    ORDER BY id
                """)

                old_contacts = old_cursor.fetchall()

            # Copy contacts
            for contact in old_contacts:

                cursor.execute("""
                    INSERT INTO contacts (
                        id,
                        owner,
                        name,
                        address,
                        phone_number
                    )
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    contact["id"],
                    user["username"],
                    contact["name"],
                    contact["address"],
                    contact["phone_number"]
                ))

            # Mark database as migrated
            cursor.execute("""
                INSERT INTO migrated_databases (database_name)
                VALUES (?)
            """, (filename,))

            connection.commit()

            print(
                f"Migrated {len(old_contacts)} contacts "
                f"for {user['username']}."
            )

        except Exception:

            connection.rollback()
            raise

        finally:

            old_connection.close()

    print("Private database migration completed!")


# =====================================
# ASSIGN ORIGINAL CONTACTS TO ADMIN
# =====================================

def assign_original_contacts_to_admin(connection):

    cursor = connection.cursor()

    # Find original admin account
    cursor.execute("""
        SELECT username
        FROM users
        WHERE role = 'admin'
        ORDER BY id
        LIMIT 1
    """)

    admin = cursor.fetchone()

    if admin is None:

        print("No admin account found. NULL contacts were not assigned.")
        return

    # Assign existing NULL contacts to admin
    cursor.execute("""
        UPDATE contacts
        SET owner = ?
        WHERE owner IS NULL
    """, (admin["username"],))

    updated_count = cursor.rowcount

    connection.commit()

    if updated_count > 0:

        print(
            f"Assigned {updated_count} original contacts "
            f"to admin: {admin['username']}"
        )

    else:

        print("No original NULL contacts found.")


# =====================================
# CREATE USER
# =====================================

def create_user(username, password_hash, role="user"):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            INSERT INTO users (
                username,
                password,
                role
            )
            VALUES (?, ?, ?)
        """, (
            username.strip(),
            password_hash,
            role
        ))

        connection.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        connection.close()


# =====================================
# GET USER BY USERNAME
# =====================================

def get_user_by_username(username):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM users
        WHERE username = ?
    """, (username,))

    user = cursor.fetchone()

    connection.close()

    return user


# =====================================
# GET USER BY ID
# =====================================

def get_user_by_id(user_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM users
        WHERE id = ?
    """, (user_id,))

    user = cursor.fetchone()

    connection.close()

    return user


# =====================================
# GET ALL USERS
# =====================================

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
