from records import AddressBook
from errors import input_error

@input_error
def show_all(book: AddressBook):
    result = ""
    for name, record in book.data.items():   
        if record.phones: 
            phones_list = "; ".join(phone.value for phone in record.phones)
        else:
            phones_list = "No phones"

        result += f"{name}: {phones_list}\n"

    return result.strip()
    