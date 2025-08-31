# Contact Manager Program

contacts = []

# Function to add a contact
def add_contact():
    print("\n--- Add New Contact ---")
    name = input("Name: ")
    phone = input("Phone Number: ")
    email = input("Email: ")
    address = input("Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("✅ Contact added successfully!")

# Function to view all contacts
def view_contacts():
    print("\n--- Contact List ---")
    if not contacts:
        print("No contacts found.")
        return

    for idx, contact in enumerate(contacts, start=1):
        print(f"{idx}. {contact['name']} - {contact['phone']}")

# Function to search for a contact
def search_contact():
    print("\n--- Search Contact ---")
    keyword = input("Enter name or phone number to search: ").lower()

    found = False
    for contact in contacts:
        if keyword in contact["name"].lower() or keyword in contact["phone"]:
            print("\nContact found:")
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            print(f"Address: {contact['address']}")
            found = True
            break

    if not found:
        print("❌ Contact not found.")

# Function to update a contact
def update_contact():
    print("\n--- Update Contact ---")
    name = input("Enter the name of the contact to update: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            print("Leave a field blank to keep the current value.")
            new_name = input(f"New Name (current: {contact['name']}): ") or contact['name']
            new_phone = input(f"New Phone (current: {contact['phone']}): ") or contact['phone']
            new_email = input(f"New Email (current: {contact['email']}): ") or contact['email']
            new_address = input(f"New Address (current: {contact['address']}): ") or contact['address']

            contact.update({
                "name": new_name,
                "phone": new_phone,
                "email": new_email,
                "address": new_address
            })

            print("✅ Contact updated successfully!")
            return

    print("❌ Contact not found.")

# Function to delete a contact
def delete_contact():
    print("\n--- Delete Contact ---")
    name = input("Enter the name of the contact to delete: ").lower()

    for i, contact in enumerate(contacts):
        if contact["name"].lower() == name:
            del contacts[i]
            print("🗑️ Contact deleted successfully!")
            return

    print("❌ Contact not found.")

# Main menu
def main():
    while True:
        print("\n===== Contact Manager =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("👋 Exiting Contact Manager. Goodbye!")
            break
        else:
            print("❗ Invalid choice. Please enter a number between 1 and 6.")

# Run the program
main()
