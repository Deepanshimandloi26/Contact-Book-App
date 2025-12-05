#empty dictionary
contacts = {}

while True:
    print('\nContact Book App')
    print('\n1. Create contact')
    print('\n2. View a contact')
    print('\n3. Update contact')
    print('\n4. Delete contact')
    print('\n5. Search contact')
    print('\n6. Count contact')
    print('\n7. View all contacts') 
    print('\n8. Exit')

    choice = input('Enter your choice =')
    
    if choice == '1':
        name = input('Enter your name = ')
        if name in contacts:
            print(f'Contact name {name} already exists!')
        else:
            age = input('Enter age = ')
            email = input("Enter email = ")
            mobile = input('Enter mobile number = ')
            contacts[name] = {'age': int(age), 'email': email, 'mobile': mobile}
        
    elif choice == '2':
        name = input('Enter contact name to view = ')
        if name in contacts:
            contact = contacts[name]
            print(f'Name: {name}, Age: {contact["age"]}, Email: {contact["email"]}, Mobile Number: {contact["mobile"]}')
        else:
            print('Contact not found')
        
    elif choice == '3':
        name = input('Enter name to update contact = ')
        if name in contacts:
            age = input('Enter updated age = ')
            email = input("Enter updated email = ")
            mobile = input('Enter updated mobile number = ')
            contacts[name] = {'age': int(age), 'email': email, 'mobile': mobile}
        else:
            print('Contact not found!')
            
    elif choice == '4':
        name = input('Enter contact name to delete = ')
        if name in contacts:
            del contacts[name]
            print(f'Contact name {name} has been deleted successfully!')
        else:
            print('Contact not found')
            
    elif choice == '5':
        search_name = input('Enter contact name to search = ')
        found = False
        for name, contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f'Found - Name: {name}, Age: {contact["age"]}, Mobile Number: {contact["mobile"]}, Email: {contact["email"]}')
                found = True
        if not found:
            print('No contact found with this name')

    elif choice == '6':
        print(f'Total contacts in your book: {len(contacts)}')
        
    elif choice == '7':
        print("\nList of all contacts saved:")
        if contacts:
            for name, contact in contacts.items():
                print(f'Name: {name}, Age: {contact["age"]}, Email: {contact["email"]}, Mobile: {contact["mobile"]}')
        else:
            print("No contacts saved yet.")
    
    elif choice == '8':
        print('Goodbye... Closing the program')
        break
    
    else:
        print("Invalid input")
