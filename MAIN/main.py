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

def read_contact_details():
    tel = input(">>>>> Enter telephone number: ")
    email = input(">>>>> Enter email address: ")
    address = input(">>>>> Enter address: ")
    return tel, email, address

def add_edit_contact(contact, tel, email, address):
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


def export_contacts():
    try:
        with open("contacts.txt", "w") as file:
            for contact in AGENDA:
                tel = AGENDA[contact]["tel"]
                email = AGENDA[contact]["email"]
                address = AGENDA[contact]["address"]
                file.write(f"{contact} | {tel} | {email} | {address}\n")
        print(">>>>> Contacts exported successfully to contacts.txt.")
    except Exception as e:
        print(">>>>> An error occurred while exporting contacts.")
        print(f"Exception details: {e}")


def import_contacts(filename):
    try:
        with open(filename, "r") as file:
            lines = file.readlines()
            for line in lines:
                details = line.strip().split(",")
                name = details[0]
                tel = details[1]
                email = details[2]
                address = details[3]

                add_edit_contact(name, tel, email, address)


    except FileNotFoundError:
        print(">>>>> The specified file was not found.")
    except Exception as e:
        print(">>>>> An error occurred while importing contacts.")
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
    print("6 - Export contacts to CSV")
    print("7 - Import contacts from CSV")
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
            tel, email, address = read_contact_details()
            add_edit_contact(contact, tel, email, address)

    elif option == "4":
        contact = input(">>>>> Enter the contact name to edit: ")

        if contact in AGENDA:
            print(f">>>>> Editing contact {contact}.")
            tel = input(">>>>> Enter new telephone number: ")
            email = input(">>>>> Enter new email address: ")
            address = input(">>>>> Enter new address: ")
            add_edit_contact(contact, tel, email, address)
        else:
            print(">>>>> Contact does not exist. Use the add option to create a new contact.")

    elif option == "5":
        contact = input(">>>>> Enter the contact name to delete: ")
        if contact in AGENDA:
            del_contact(contact)
        else:
            print(">>>>> Contact not found.")

    elif option == "6":
        export_contacts()

    elif option == "7":
        filename = input(">>>>> Enter the filename to import contacts from: ")
        import_contacts(filename)

    elif option == "0":
        print("--------------------------------------------------------")
        print(">>>>> Exiting the agenda. Goodbye!")
        print("--------------------------------------------------------")
        break
    else:
        print(">>>>> Invalid option selected.")
    print("--------------------------------------------------------")