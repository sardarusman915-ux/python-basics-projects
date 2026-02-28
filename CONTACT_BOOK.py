#CONTACT BOOK 

def save_contact(name, phone, email):
    with open("contacts.txt", "a") as file:     # "a" not "w"!
        file.write(f"{name},{phone},{email}\n")  # simple CSV format
    print(f" Contact saved: {name}")

def show_contacts():
    print("\n=== All Contacts ===\n")
    try:
        with open("contacts.txt", "r") as file:
            contacts = 0
            for line in file:                        # read line by line
                data  = line.strip().split(",")      # split each line
                name  = data[0]
                phone = data[1]
                email = data[2]
                contacts += 1
                print(f"Contact #{contacts}")
                print(f"  Name  : {name}")
                print(f"  Phone : {phone}")
                print(f"  Email : {email}")
                print("-" * 30)

        if contacts == 0:
            print("No contacts saved yet!")

    except FileNotFoundError:
        print(" No contacts found! Add some first.")

# Main Program
print("===  Contact Book ===\n")

while True:
    print("\n1. Add Contact")
    print("2. Show Contacts")
    print("3. Quit")

    choice = input("\nChoose option (1/2/3): ").strip()

    if choice == "1":
        name  = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")
        save_contact(name, phone, email)

    elif choice == "2":
        show_contacts()

    elif choice == "3":
        print(" Goodbye!")
        break

    else:
        print(" Invalid option! Choose 1, 2 or 3")
