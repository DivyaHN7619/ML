CONTACT_FILE = "contacts.txt"


# Add a new contact
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    with open(CONTACT_FILE, "a") as file:
        file.write(f"{name}|{phone}|{email}\n")

    print("Contact added successfully!")


# View all contacts
def view_contacts():
    try:
        with open(CONTACT_FILE, "r") as file:
            contacts = file.readlines()

        if not contacts:
            print("No contacts found.")
            return

        print("\n----- CONTACT LIST -----")

        for contact in contacts:
            name, phone, email = contact.strip().split("|")

            print(f"Name  : {name}")
            print(f"Phone : {phone}")
            print(f"Email : {email}")
            print("------------------------")

    except FileNotFoundError:
        print("No contacts found.")


# Search for a contact
def search_contact():
    search_name = input("Enter name to search: ").lower()

    try:
        with open(CONTACT_FILE, "r") as file:
            contacts = file.readlines()

        found = False

        for contact in contacts:
            name, phone, email = contact.strip().split("|")

            if search_name in name.lower():
                print("\nContact found!")
                print(f"Name  : {name}")
                print(f"Phone : {phone}")
                print(f"Email : {email}")

                found = True

        if not found:
            print("Contact not found.")

    except FileNotFoundError:
        print("No contacts found.")


# Main menu
def main():
    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact()

        elif choice == "2":
            view_contacts()

        elif choice == "3":
            search_contact()

        elif choice == "4":
            print("Thank you for using Contact Book!")
            break

        else:
            print("Invalid choice. Please try again.")


# Start the program
main()