# Simple Python Password Manager

passwords = {
    "gmail": "GmailPassword123",
    "discord": "DiscordPassword456",
    "roblox": "RobloxPassword789",
    "instagram": "InstagramPassword321"
}

while True:
    print("\n=== Password Manager ===")
    print("1. Show accounts")
    print("2. Get password")
    print("3. Add password")
    print("4. Delete password")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("\nSaved accounts:")
        for account in passwords:
            print("-", account)

    elif choice == "2":
        account = input("Enter account name: ")

        if account in passwords:
            print("Password:", passwords[account])
        else:
            print("Account not found.")

    elif choice == "3":
        account = input("Account name: ")
        password = input("Password: ")

        passwords[account] = password
        print("Password saved!")

    elif choice == "4":
        account = input("Account to delete: ")

        if account in passwords:
            del passwords[account]
            print("Password deleted!")
        else:
            print("Account not found.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")
