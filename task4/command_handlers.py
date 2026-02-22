from decorators import input_error

@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added!"

@input_error
def change_contact(args, contacts):
    name, new_phone = args
    contacts[name] = new_phone
    return "Contact changed!"

@input_error
def show_phone(args, contacts):
    name = args[0]
    phone = contacts[name]
    return phone

@input_error
def show_all(contacts):
    formated_contacts_strings_list = [f"{key} - {value}" for key, value in contacts.items()]
    return "\n".join(formated_contacts_strings_list)

