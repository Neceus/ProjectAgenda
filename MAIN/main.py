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
    if AGENDA:
        for contact in AGENDA:
            search_contact(contact)
    else:
        print(">>>>> No contacts found in the agenda.")

def search_contact(contact):
        print("CONTACT INFORMATION")
        print("Name:", contact)
        print("Telephone:", AGENDA[contact]["tel"])
        print("Email:", AGENDA[contact]["email"])
        print("Address:", AGENDA[contact]["address"])
        print("--------------------------------------------------------")

def add_edit_contact(contact):
    tel = input(">>>>> Enter telephone number: ")
    email = input(">>>>> Enter email address: ")
    address = input(">>>>> Enter address: ")

    AGENDA[contact] = {
        "tel": tel,
        "email": email,
        "address": address,
    }
    print(f">>>>> Contact {contact} added/edited successfully.")

def del_contact(contact):
        try:
            AGENDA.pop(contact)
            print()
            print(f"Contact {contact} deleted successfully.")
            print()
        except KeyError:
            print(">>>>> Contact not found.")
        except Exception as e:
            print(">>>>> An unexpected error occurred while deleting the contact.")
            print(f"Exception details: {e}")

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

while True:
    print_menu()
    print("--------------------------------------------------------")
    option = input("Select an option: ")
    if option == "1":
        show_contacts()
    elif option == "2":
        contact = input(">>>>> Enter the contact name to search: ")
        if contact in AGENDA:
            search_contact(contact)
        else:
            print(">>>>> Contact not found.")
    elif option == "3":
        contact = input(">>>>> Enter the contact name to add: ")

        try:
            AGENDA[contact]
            print(f">>>>> Contact {contact} already exists. Use edit option to modify.")
            continue

        except KeyError:
            add_edit_contact(contact)

    elif option == "4":
        contact = input(">>>>> Enter the contact name to edit: ")

        try:
            AGENDA[contact]
            print(f">>>>> Editing contact {contact}.")
            add_edit_contact(contact)

        except KeyError:
            print(">>>>> Contact does not exist. Use the add option to create a new contact.")
            continue

    elif option == "5":
        contact = input(">>>>> Enter the contact name to delete: ")
        if contact in AGENDA:
            del_contact(contact)
        else:
            print(">>>>> Contact not found.")
    elif option == "0":
        print("--------------------------------------------------------")
        print(">>>>> Exiting the agenda. Goodbye!")
        print("--------------------------------------------------------")
        break
    else:
        print(">>>>> Invalid option selected.")
    print("--------------------------------------------------------")