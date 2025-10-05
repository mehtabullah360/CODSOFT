contacts = {}

while True:
    print("\nContact Book Menu:")
    print("1. Add a contact")
    print("2. View all contacts")
    print("3. Find a contact")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        name = input("Enter the contact's name: ")
        phone = input("Enter their phone number: ")
        contacts[name] = phone
        print(f"{name} was added to your contacts.")
        
    elif choice == '2':
        if not contacts:
            print("Your contact book is empty.")
        else:
            print("\n--- Your Contacts ---")
            for name, phone in contacts.items():
                print(f"Name: {name}, Phone: {phone}")
            print("---------------------")

    elif choice == '3':
        search_name = input("Enter the name to search for: ")
        if search_name in contacts:
            print(f"Name: {search_name}, Phone: {contacts[search_name]}")
        else:
            print(f"{search_name} not found in your contacts.")
            
    elif choice == '4':
        print("Goodbye!")
        break
        
    else:
        print("Invalid choice. Please pick a number from the menu.")