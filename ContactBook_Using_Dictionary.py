contacts={}

while True:
    print("1.add contact")
    print("2.search contact")
    print("3.update contact")
    print("4.delete contact")
    print("5.display all contacts")
    print("6.exit")
    
    choice=input("Enter your choice:")
    
    #add contact
    if choice=="1":
        name=input("Enter name:")
        phone=int(input("Enter contact number:"))
        contacts[name]=phone
        print("Contact Added Successfully!!")

    #search Contact
    elif choice=="2":
        name=input("Enter name search:")
        if name in contacts:
            print("Phone Number",contacts[name])
        else:
            print("Contact Not found")
    #update contact
    elif choice=="3":
        name=input("Enter name to update:")
        if name in contacts:
            new_phone=int("Enter new contact number:")
            contacts[name]=new_phone
            print("Contact Updated Successfully!!")
        else:
            print("Contact Not found")
    #delete contact
    elif choice=="4":
        name=input("Enter name to datele:")
        if name in contacts:
            del contacts[name]
            print("Contact deleted Successfully!!")
        else:
            print("Contact Not Found")
    #display All contact
    elif  choice=="5":
        if contacts:
            print("\nAll Contacts:")
            for name, phone in contacts.items():
                print(name, ":", phone)
        else:
            print("No Contacts Available!")
    #Exit
    elif choice=="6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")
    

