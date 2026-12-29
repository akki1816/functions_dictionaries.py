
contacts = {}

def add_contact():
    name = input("Enter name: ")
    number = input("Enter phone number: ")
    contacts[name] = number
    print("Contact added!")

def search_contact():
    name = input("Enter name: ")
    if name in contacts:
        print("Phone:", contacts[name])
    else:
        print("Contact not found!")

def update_contact():
    name = input("Enter name: ")
    if name in contacts:
        contacts[name] = input("Enter new number: ")
        print("Contact updated!")
    else:
        print("Contact not found!")

def delete_contact():
    name = input("Enter name: ")
    if name in contacts:
        del contacts[name]
        print("Contact deleted!")
    else:
        print("Contact not found!")

while True:
    print("\n1.Add 2.Search 3.Update")
    print("4.Delete 5.Display 6.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print(contacts)
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
