from database import engine, SessionLocal
from model import Base, Password


# Create the database tables
Base.metadata.create_all(engine)

# Create a database session
session = SessionLocal()


while True:
    print("\n=== Password Manager ===")
    print("1. Show accounts")
    print("2. Get password")
    print("3. Add password")
    print("4. Delete password")
    print("5. Exit")

    choice = input("Choose an option: ")

    # Show accounts
    if choice == "1":
        passwords = session.query(Password).all()

        print("\nSaved accounts:")

        if passwords:
            for item in passwords:
                print("-", item.account)
        else:
            print("No accounts saved.")

    # Get password
    elif choice == "2":
        account = input("Enter account name: ")

        item = session.query(Password).filter_by(
            account=account
        ).first()

        if item:
            print("Password:", item.password)
        else:
            print("Account not found.")

    # Add password
    elif choice == "3":
        account = input("Account name: ")
        password = input("Password: ")

        existing = session.query(Password).filter_by(
            account=account
        ).first()

        if existing:
            print("That account already exists.")
        else:
            new_password = Password(
                account=account,
                password=password
            )

            session.add(new_password)
            session.commit()

            print("Password saved!")

    # Delete password
    elif choice == "4":
        account = input("Account to delete: ")

        item = session.query(Password).filter_by(
            account=account
        ).first()

        if item:
            session.delete(item)
            session.commit()

            print("Password deleted!")
        else:
            print("Account not found.")

    # Exit
    elif choice == "5":
        print("Goodbye!")
        session.close()
        break

    else:
        print("Invalid option.")
