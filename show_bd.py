from records import AddressBook
from errors import input_error

@input_error
def show_birthday(args, book: AddressBook):
    name, *_ = args
    record = book.find(name)
    
    if record is None:
        return "Contact not found."
    if not record.birthday:
        return "Birthday not found."
   
    return f"{name}: {record.birthday.value.strftime('%d.%m.%Y')}"
