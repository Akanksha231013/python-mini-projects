def show_menu():
    print("\n===== CONTACT BOOK MENU =====")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")


def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email (optional): ")

    contacts[name.lower()] = {
        "name": name,
        "phone": phone,
        "email": email
    }

    print("Contact added successfully!")


def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- All Contacts ---")
    for contact in contacts.values():
        print(f"Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")


def search_contact(contacts):
    name = input("Enter name to search: ").lower()

    if name in contacts:
        c = contacts[name]
        print(f"\nFound Contact:\nName: {c['name']}\nPhone: {c['phone']}\nEmail: {c['email']}")
    else:
        print("Contact not found.")


def delete_contact(contacts):
    name = input("Enter name to delete: ").lower()

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")


def main():
    contacts = {}

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Exiting Contact Book.")
            break
        else:
            print("Invalid choice! Please enter between 1-5.")


main()
1