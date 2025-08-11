from Agenda3.classes.contact import Contact
from Agenda3.classes.data_base_file import DataBaseFile


class ConfigDaoFile:

    def __init__(self):
        database = DataBaseFile()
        self.database_file = database

    def turn_a_dictionary_into_contact(self, dictionary):
        name = dictionary["name"]
        phone = dictionary["phone"]

        contact = Contact(name, phone)
        return contact


    def list_of_contacts(self):
        data_list = self.database_file.read_database()
        contact_list = []

        for dictionary in data_list:
            new_dict = self.turn_a_dictionary_into_contact(dictionary)
            contact_list.append(new_dict)

        return contact_list


    def check_if_a_contact_exists(self, contact: Contact):
        contacts_list = self.list_of_contacts()
        validator = False

        for obj in contacts_list:
            if (obj.name == contact.name) and (obj.phone == contact.phone):
                validator = True
                break

        return validator

    def convert_contacts_to_dictionaries(self):
        contacts_list = self.list_of_contacts()
        dict_list = []

        for contact in contacts_list:
            new_dict = contact.convert_contact_to_dictionary()
            dict_list.append(new_dict)

        return dict_list

    def update_saved_dictionary(self, dictionary: dict, dict_list:list[dict], new_name: str, new_phone: int):
        for contact_dict in dict_list:
            if contact_dict == dictionary:
                contact_dict.update({"name": new_name,
                                     "phone": new_phone})
                break

        self.database_file.write_database(dict_list)

    def remove_dictionary(self, dict_contact: dict, dict_list: list[dict]):
        while dict_contact in dict_list:
            dict_list.remove(dict_contact)

        return dict_list