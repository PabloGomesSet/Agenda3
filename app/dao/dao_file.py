

from Agenda3.classes.contact import Contact
from Agenda3.classes.data_base_file import DataBaseFile
from Agenda3.config.config_dao_file import ConfigDaoFile


class DaoFile:
    def __init__(self):
        self.database_file = DataBaseFile()
        self.config_dao = ConfigDaoFile()

    def add_contact(self, name: str, phone: int):
        contact = Contact(name, phone)

        list_contact = self.database_file.read_database()
        dict_contact = contact.convert_contact_to_dictionary()

        list_contact.append(dict_contact)

        self.database_file.write_database(list_contact)
        return "Contato salvo no banco."

    def show_contacts(self):
        contact_list = self.config_dao.list_of_contacts()

        for contact in contact_list:
            print(contact.name, contact.phone)

    def search_for_contact(self, name: str):
        dict_list = self.config_dao.list_of_contacts()
        personalized_search_result = list()

        for contact in dict_list:
            if name == contact.name:
                personalized_search_result.append(contact)

        return personalized_search_result

    def edit_contact(self, contact, new_name, new_phone):
        dictionary = contact.convert_contact_to_dictionary()
        dict_list = self.database_file.read_database()

        return (self.config_dao.update_saved_dictionary
                (dictionary, dict_list, new_name, new_phone))

    def delete_contact(self, number: int):
        return_message = "Não dá pra remover pois o contato nao existe."
        dictionary = self.return_linked_dictionary_number(number)

        if dictionary:
            dict_list = self.database_file.read_database()

            updated_list = (self.config_dao.remove_dictionary
                            (dictionary, dict_list))

            self.database_file.write_database(updated_list)
            return_message = "Contato removido da agenda."
        return return_message

    def all_numbers_of_a_person(self, name) -> list[dict]:
        numbers_of_person = []
        dicts_list = self.database_file.read_database()

        for item in dicts_list:
            if name in item:
                numbers_of_person.append(dict)
        return numbers_of_person

    def return_linked_dictionary_number(self, number) -> dict:
        dicts_list = self.database_file.read_database()

        for item in dicts_list:
            if number == item.get("phone"):
               return item
        return {}