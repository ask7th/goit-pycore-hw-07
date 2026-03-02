from records import AddressBook, Record
from errors import input_error

@input_error
def add_birthday(args, book: AddressBook):
    if len(args) < 2:
        raise IndexError
    name, bd, *_ = args
    record = book.find(name)
    
    if record is None:
        return "Contact not found."
   
    record.add_birthday(bd)

    return "Birthday added."