from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value         # Store the actual value of the field

    def __str__(self):
        return str(self.value)        # Convert value to string when we print it

class Name(Field):
    pass

class Phone(Field):
    def __init__(self, value):        
        if not (value.isdigit() and len(value) == 10): # Validate that phone number is exactly 10 digits and all digits
            raise ValueError("Phone number must be 10 digits")
        super().__init__(value)

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number):
        phone = Phone(phone_number)
        self.phones.append(phone)

    def remove_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                self.phones.remove(phone)
                return True             # Return True to show removal was successful
        return False                 # Return False if phone wasn't found

    # Change an existing phone number to a new one
    def edit_phone(self, old_phone, new_phone):
        # Find the phone we want to change
        # Example: Looking to change "1234567890" to "1112223333"
        for phone in self.phones:
            if phone.value == old_phone:
                if not (new_phone.isdigit() and len(new_phone) == 10):                 # Example: Check that "1112223333" is 10 digits
                    raise ValueError("New phone number must be 10 digits")
                # Update the phone's value
                phone.value = new_phone
                return True  # Success
        # If we get here, the old phone wasn't found
        raise ValueError("Phone number not found")

    # Find a specific phone number in this contact
    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        # Return None if phone not found
        return None

    def __str__(self):
        phone_str = '; '.join(p.value for p in self.phones)
        return f"Contact name: {self.name.value}, phones: {phone_str}"

class AddressBook(UserDict):                # AddressBook: Class for the entire contact book
    def add_record(self, record):
        self.data[record.name.value] = record        # Example: If record is Record("John"), store as {"John": Record("John")}

    def find(self, name):
        if name in self.data:
            return self.data[name]
        # Return None if contact not found
        return None

    def delete(self, name):
        if name in self.data:
            del self.data[name]
            return True  # Success
        return False  # Contact not found

# ===========================
# TESTING THE PROGRAM
# ===========================

# This code runs only if we run this file directly (not if imported)
if __name__ == "__main__":
    book = AddressBook()

    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Add John's record to our address book
    book.add_record(john_record)

    # Create and add a contact for Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Display all contacts in the book
    print("=== All contacts ===")
    for name, record in book.data.items():
        print(record)

    print("\n=== Editing John's phone ===")
    john = book.find("John")
    if john:
        john.edit_phone("1234567890", "1112223333")
        print(john)

    print("\n=== Finding specific phone ===") 
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")

    print("\n=== Deleting Jane ===")
    book.delete("Jane")
    
    print("\n=== Remaining contacts ===")
    for name, record in book.data.items():
        print(record)