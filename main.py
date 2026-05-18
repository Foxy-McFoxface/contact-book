def add_contact():
    name = input("Enter contact's name: ")
    surname = input("Enter contact's surname: ")
    phone_number = input("Enter contact's phone number: ")

    file = open("contacts.txt", "a")
    file.write(f"{name}, {surname}, {phone_number}\n")
    file.close()

    print("Contact saved.")

def view_contacts():
    try:
        file = open("contacts.txt", "r")
        contacts = file.readlines()
        file.close()
        print("\nCONTACTS:")

        for contact in contacts:
            data = contact.strip().split(", ")
            print(f"Name: {data[0]}")
            print(f"Surname: {data[1]}")
            print(f"Phone Number: {data[2]}")

    except:
        print("No contacts found.")

def search_contact():
    name = input("Enter contact's name to search: ")
    try:
        file = open("contacts.txt", "r")
        contacts = file.readlines()
        file.close()
        for contact in contacts:
            data = contact.strip().split(", ")
            if data[0] == name:
                print(f"Name: {data[0]}")
                print(f"Surname: {data[1]}")
                print(f"Phone Number: {data[2]}")
                return
        print("Contact not found.")
    except:
        print("No contacts found.")


def delete_contact(contact):
    contact.clear()
    print("Contact deleted.")

while True:

    print("\nCONTACT BOOK")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_contact()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        search_contact()
    elif choice == '4':
        delete_contact()
    elif choice == '5':
        print("Exiting the program.")
        break
    else:        
        print("Invalid choice. Please try again.") 