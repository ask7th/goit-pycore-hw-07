from records import AddressBook
from errors import input_error

@input_error
def birthdays(book: AddressBook):
    upcoming = book.get_upcoming_birthdays()
    if not upcoming:
        return "No upcoming birthdays."
    result = ""
    for item in upcoming:   
        result += f"{item['name']}: {item['congratulation_date']}\n"

    return result.strip()
    