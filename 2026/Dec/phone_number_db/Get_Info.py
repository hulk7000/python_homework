
from Database import get_connection
from Model import Contact


# =====================================
# 1. ADD A NEW CONTACT
# =====================================

def add_contact(owner, name, address, phone_number):

    connection = get_connection()
    cursor = connection.cursor()

    try:

        cursor.execute("""
            INSERT INTO contacts (owner, name, address, phone_number)
            VALUES (?, ?, ?, ?)
        """, (owner, name, address, phone_number))

        connection.commit()

        print("Contact added successfully!")

    finally:
        connection.close()


# =====================================
# 2. GET ALL CONTACTS
# =====================================

def get_all_contacts(owner):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM contacts
        WHERE owner = ?
        ORDER BY id
    """, (owner,))

    rows = cursor.fetchall()
    connection.close()

    contacts = []

    for row in rows:

        contact = Contact(
            owner=row["owner"],
            name=row["name"],
            address=row["address"],
            phone_number=row["phone_number"],
            contact_id=row["id"]
        )

        contacts.append(contact)

    return contacts


# =====================================
# 3. SEARCH CONTACT BY NAME
# =====================================

def search_contact(owner, name):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM contacts
        WHERE owner = ?
        AND name LIKE ?
        ORDER BY id
    """, (owner, '%' + name + '%'))

    rows = cursor.fetchall()
    connection.close()

    contacts = []

    for row in rows:

        contact = Contact(
            owner=row["owner"],
            name=row["name"],
            address=row["address"],
            phone_number=row["phone_number"],
            contact_id=row["id"]
        )

        contacts.append(contact)

    return contacts


# =====================================
# 4. UPDATE CONTACT
# =====================================

def update_contact(owner, contact_id, name, address, phone_number):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE contacts
        SET name = ?,
            address = ?,
            phone_number = ?
        WHERE id = ?
        AND owner = ?
    """, (name, address, phone_number, contact_id, owner))

    connection.commit()

    updated = cursor.rowcount > 0

    connection.close()

    return updated


# =====================================
# 5. DELETE CONTACT
# =====================================

def delete_contact(owner, contact_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM contacts
        WHERE id = ?
        AND owner = ?
    """, (contact_id, owner))

    connection.commit()

    deleted = cursor.rowcount > 0

    connection.close()

    return deleted


# =====================================
# 6. GET ONE CONTACT BY ID
# =====================================

def get_contact_by_id(owner, contact_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM contacts
        WHERE id = ?
        AND owner = ?
    """, (contact_id, owner))

    row = cursor.fetchone()

    connection.close()

    if row:

        return Contact(
            owner=row["owner"],
            name=row["name"],
            address=row["address"],
            phone_number=row["phone_number"],
            contact_id=row["id"]
        )

    return None
