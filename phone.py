from records import AddressBook
from errors import input_error

@input_error
def show_phone(args, book: AddressBook):
    name, *_ = args
    record = book.find(name)

    if record is None:
        return "Contact not found."
    if not record.phones:
        return "Phone not found."
    
    phones_list = "; ".join(phone.value for phone in record.phones)
    return f"{name}: {phones_list}"
    