import csv
import re

file_path = "files/phonebook_raw.csv"

def file_reader():
    with open(file_path, encoding="utf-8") as f:
        rows = csv.reader(f, delimiter=",")
        header = next(rows)
        contacts_list = list(rows)
    return header, contacts_list


def fix_contacts():
    header, contacts_list = file_reader()

    fixed_contacts = {}

    for row in contacts_list:
        names = " ".join(row[:3]).split()

        lastname = names[0] if len(names) > 0 else ''
        firstname = names[1] if len(names) > 1 else ''
        surname = names[2] if len(names) > 2 else ''
        organization = row[3] if row[3] else ''
        position = row[4] if row[4] else ''
        phone = phone_formatter(row[5]) if row[5] else ''
        email = row[6] if row[6] else ''
    
        key = (lastname.lower(), firstname.lower())
        if key not in fixed_contacts:
            fixed_contacts[key] = [lastname, firstname, surname, organization, position, phone, email]
        else:
            doubles = fixed_contacts[key]
            if surname and not doubles[2]:
                doubles[2] = surname
            if organization and not doubles[3]:
                doubles[3] = organization
            if position and not doubles[4]:
                doubles[4] = position
            if phone and not doubles[5]:
                doubles[5] = phone
            if email and not doubles[6]:
                doubles[6] = email
    return header, list(fixed_contacts.values())


def phone_formatter(phone):
    if not phone:
        return ''

    pattern = r'(\+7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(?:\s*\(?(доб\.?)\s*(\d+)\)?)?'
    if 'доб.' in phone or 'доб' in phone:
        replace_pattern = r'+7(\2)\3-\4-\5 доб.\7'
    else:
        replace_pattern = r'+7(\2)\3-\4-\5'
    fixed_phone_format = re.sub(pattern, replace_pattern, phone)
    return fixed_phone_format


def write_changes():
    header, fixed_contacts = fix_contacts()
    with open("files/phonebook.csv", "w", encoding="utf-8") as f:
        datawriter = csv.writer(f, delimiter=',')
        datawriter.writerow(header)
        datawriter.writerows(fixed_contacts)


if __name__ == "__main__":
    write_changes()