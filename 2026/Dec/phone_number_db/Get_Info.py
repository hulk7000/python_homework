
from Database import get_user_connection
from Model import Contact


# 1. Add a new contact
def add_contact(user_id, name, address, phone_number):

    connection = get_user_connection(user_id)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO contacts (name, address, phone_number)
        VALUES (?, ?, ?)
    """, (name, address, phone_number))

    connection.commit()
    connection.close()

    print("Contact added successfully!")


# 2. Get all contacts
def get_all_contacts(user_id):

    connection = get_user_connection(user_id)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM contacts")
    rows = cursor.fetchall()

    connection.close()

    contacts = []

    for row in rows:
        contact = Contact(
            name=row[1],
            address=row[2],
            phone_number=row[3],
            contact_id=row[0]
        )

        contacts.append(contact)

    return contacts


# 3. Search for a contact by name
def search_contact(user_id, name):

    connection = get_user_connection(user_id)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM contacts WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    rows = cursor.fetchall()
    connection.close()

    contacts = []

    for row in rows:
        contact = Contact(
            row[1],
            row[2],
            row[3],
            contact_id=row[0]
        )

        contacts.append(contact)

    return contacts


# 4. Update contact information
def update_contact(user_id, contact_id, name, address, phone_number):

    connection = get_user_connection(user_id)
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE contacts
        SET name = ?, address = ?, phone_number = ?
        WHERE id = ?
    """, (name, address, phone_number, contact_id))

    connection.commit()

    connection.close()


# 5. Delete a contact
def delete_contact(user_id, contact_id):

    connection = get_user_connection(user_id)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM contacts WHERE id = ?",
        (contact_id,)
    )

    connection.commit()
    connection.close()


# 6. Get one contact by ID
def get_contact_by_id(user_id, contact_id):

    connection = get_user_connection(user_id)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM contacts WHERE id = ?",
        (contact_id,)
    )

    row = cursor.fetchone()
    connection.close()

    if row:
        return Contact(
            row[1],
            row[2],
            row[3],
            contact_id=row[0]
        )

    return None
