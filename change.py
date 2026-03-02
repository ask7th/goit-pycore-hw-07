from records import AddressBook
from errors import input_error

@input_error
def change_contact(args, book: AddressBook):
    if len(args) < 3:
        raise IndexError
    name, old_phone, new_phone = args
    record = book.find(name)

    if record is None:
        return "Contact not found."
    
    result = record.edit_phone(old_phone, new_phone)
    
    if result is None:
        return "Phone not found."
    
    return "Contact updated."