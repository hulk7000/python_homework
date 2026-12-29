
class Contact:

    def __init__(self,owner, name, address, phone_number, contact_id=None):

        self.id = contact_id
        self.owner = owner
        self.name = name
        self.address = address
        self.phone_number = phone_number

    def __str__(self):
        return (
            f"ID: {self.id}\n"
            f"Owner: {self.owner}\n"
            f"Name: {self.name}\n"
            f"Address: {self.address}\n"
            f"Phone: {self.phone_number}"
        )
