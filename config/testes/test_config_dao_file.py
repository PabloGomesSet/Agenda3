
from Agenda3.app.dao.dao_file import DaoFile
from Agenda3.classes.contact import Contact
from Agenda3.config.config_dao_file import ConfigDaoFile


def test_convert_dictionary_to_contact():
    dict_contact = {"name": "fulano",
                    "phone": 10}

    config_dao_file = ConfigDaoFile()
    converted_contact = config_dao_file.turn_a_dictionary_into_contact(dict_contact)

    assert isinstance(converted_contact, Contact)
    assert converted_contact.name == dict_contact["name"]
    assert converted_contact.phone == dict_contact["phone"]


def test_from_data_to_contact_objects():
    config_dao_file = ConfigDaoFile()
    contacts = config_dao_file.list_of_contacts()

    for obj in contacts:
        assert isinstance(obj, Contact)

def test_check_if_a_contact_exists():

    config_dao_file = ConfigDaoFile()

    dao = DaoFile()
    dao.add_contact("xandao", 0)

    contact  = Contact("xandao", 0)
    valor = config_dao_file.check_if_a_contact_exists(contact)

    assert valor == True


# def test_update_dictionary_of_a_list():
#     config_dao_file = ConfigDaoFile()
#
#     dictionary = {"name": "xandao"
#                "phone": 0}
#
#     name = "alexandre"
#     phone = 1
#
#     dict_list = config_dao_file.convert_contacts_to_dictionaries()
#
#     config_dao_file.update_saved_dictionary(
#         dictionary, dict_list, name, phone
#     )
#
#     lista = config_dao_file.list_of_contacts()
#
#     dictionary_edited = {"name": name, "phone": phone}
#     assert dictionary_edited in lista


def test_remove_dictionary():
    config_dao_file = ConfigDaoFile()
    dictionary = {"name": "xandao",
                  "phone": 0}

    dict_list = config_dao_file.convert_contacts_to_dictionaries()
    l = config_dao_file.remove_dictionary(dictionary, dict_list)

    print(l)
    assert dictionary not in l
