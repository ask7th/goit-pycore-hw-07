from collections import UserDict
from datetime import datetime, timedelta
import re

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if not re.fullmatch(r"\d{10}", value):
            raise ValueError("Phone should contain 10 dig")
        
        super().__init__(value)

class Birthday(Field):
    def __init__(self, value):
        try:
            # Додайте перевірку коректності даних
            # та перетворіть рядок на об'єкт datetime
            if not re.fullmatch(r'\d{2}.\d{2}.\d{4}', value):
                raise ValueError
        
            bd = datetime.strptime(value, "%d.%m.%Y")
            super().__init__(bd)

        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_birthday(self, bd):
        self.birthday = Birthday(bd)

    def add_phone(self, phone):
        self.phones.append(Phone(phone))
    
    def find_phone(self, phone):
        return next((p for p in self.phones if p.value == phone), None)
    
    def edit_phone(self, old_phone, new_phone):
        phone = self.find_phone(old_phone)
        if phone is None:
            return None
        index = self.phones.index(phone)
        self.phones[index] = Phone(new_phone)
        
        return True
        
    def remove_phone(self, phone_remove):
        phone = self.find_phone(phone_remove)
        if phone is None:
            return None
        self.phones.remove(phone)
        return True

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"
    

class AddressBook(UserDict):
    def __init__(self):
        self.data = {}

    def add_record(self, record):
        self.data[record.name.value] = record
    
    def find(self, name):
        record = self.data.get(name)
        if record:
            return record
    
    def delete(self, name):
        if name in self.data:
            del self.data[name]
            return "Name deleted."
    
    def get_upcoming_birthdays(self):
        today = datetime.today().date()
        end_date = today + timedelta(days=6)
        birthdays_list = []
        
        for record in self.data.values():
            if not record.birthday:
                continue
            
            bday = record.birthday.value.date()
            bday_this_year = bday.replace(year=today.year)

            if bday_this_year < today:
                bday_this_year = bday.replace(year = today.year + 1)

            if today <= bday_this_year <= end_date:
                
                if bday_this_year.weekday() == 5:
                    congratulation_date = bday_this_year + timedelta(days=2)
                elif bday_this_year.weekday() == 6:
                    congratulation_date = bday_this_year + timedelta(days=1)
                else:
                    congratulation_date = bday_this_year

                birthdays_list.append({
                    "name": record.name.value,
                    "congratulation_date": congratulation_date.strftime("%d.%m.%Y")
                })

        return birthdays_list
