from records import AddressBook, Record
from errors import input_error

@input_error
def add_contact(args, book: AddressBook):
    if len(args) < 2:
        raise IndexError
    name, phone, *_ = args
    record = book.find(name)
    if record is None:
        record = Record(name)
        book.add_record(record)
        
    if phone:
        record.add_phone(phone)

    return "Contact updated."