# Task-2: Simple Contact Book

# Function to add a new contact
def add_contact():
    # Take input from user for name and phone number
    name = input("Enter the name: ")
    phone = input("Enter the Phone Number: ")
    

    # Store contact in dictionary (not used further but shows concept of dictionaries)
    contact = {name: phone}
    
    # Open contacts.txt in append mode so new contacts are added at the end
    with open("contacts.txt", "a") as file:
        file.write(f"{name}: {phone}\n")  # Save contact in file in "name: phone" format
    
    # Confirmation message for user
    print(f"Contact {name} added successfully")


# Function to view all saved contacts
def view_contacts():
    try:
        # Open contacts.txt in read mode to fetch saved contacts
        with open("contacts.txt", "r") as file:
            contacts = file.readlines()  # Read all lines into a list
        
        # Check if the file is not empty
        if contacts:
            print(f"\n--- Saved Contacts: ---")
            # Loop through each contact line and split it into name and phone
            for contact in contacts:
                name, phone = contact.strip().split(":")
                print(f"Name: {name}, Phone: {phone}")
        else:
            print("No Contacts Found")  # If file exists but is empty
    except FileNotFoundError:
        # If contacts.txt file does not exist yet
        print("No Contact File Found!")


# Main function to display menu and run the contact book
def contact_book():
    while True:
        # Display menu options
        print("\n--- Contact Book ---")
        print("1. Add Contacts")
        print("2. View Contacts")
        print("3. Exit")
        
        # Take user choice
        choice = input("Enter Your Choice: ")
        
        # Call respective functions based on choice
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            print("Exiting the Program!")
            break  # Exit the loop to end program
        else:
            print("Invalid Choice! Please Enter Again")


# Run the program
contact_book()
