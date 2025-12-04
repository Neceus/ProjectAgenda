AGENDA = {}

AGENDA["nick"] = {
    "tel": "98433-2922",
    "email": "nick@email.com",
    "address": "Warsaw Avenue, 1945",
}

AGENDA["dmitry"] = {
    "tel": "98765-4321",
    "email": "dmitry@email.com",
    "address": "Chernobyl Street, 420",
}

def show_contacts():
    for contact in AGENDA:
        search_contact(contact)

def search_contact(contact):
        print("CONTACT INFORMATION")
        print("Name:", contact)
        print("Telephone:", AGENDA[contact]["tel"])
        print("Email:", AGENDA[contact]["email"])
        print("Address:", AGENDA[contact]["address"])
        print("--------------------------------------------------------")

def add_edit_contact(contact, tel, email, address):
    AGENDA[contact] = {
        "tel": tel,
        "email": email,
        "address": address,
    }
    print(f"Contact {contact} added/edited successfully.")

def del_contact(contact):
        AGENDA.pop(contact)
        print(f"Contact {contact} deleted successfully.")

def print_menu():
    print("--------------------------------------------------------")
    print("X==X CONTACT AGENDA X==X")
    print("--------------------------------------------------------")
    print("1 - Show all contacts")
    print("2 - Search contact")
    print("3 - Add contact")
    print("4 - Edit contact")
    print("5 - Delete contact")
    print("0 - Exit")

print_menu()

option = input("Select an option: ")

if option == "1":
    show_contacts()
elif option == "2":
    contact = input("Enter the contact name to search: ")
    if contact in AGENDA:
        search_contact(contact)
    else:
        print("Contact not found.")
elif option == "3" or option == "4":
    contact = input("Enter the contact name to add or edit: ")
    tel = input("Enter telephone number: ")
    email = input("Enter email address: ")
    address = input("Enter address: ")
    add_edit_contact(contact, tel, email, address)
elif option == "5":
    contact = input("Enter the contact name to delete: ")
    if contact in AGENDA:
        del_contact(contact)
    else:
        print("Contact not found.")
elif option == "0":
    print("Exiting the agenda. Goodbye!")
else:
    print("Invalid option selected.")