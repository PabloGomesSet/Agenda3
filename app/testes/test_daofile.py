import os.path
from Agenda3.app.dao.dao_file import DaoFile
from Agenda3.classes.contact import Contact
from Agenda3.classes.data_base_file import DataBaseFile
from Agenda3.config.config_dao_file import ConfigDaoFile


def test_init():
    dao = DaoFile()
    d_db = dao.database_file

    assert isinstance(d_db, DataBaseFile)

def test_add_contact():
    name, phone = "fulano de tal",  99999
    db = DataBaseFile()

    penultimate_modification = os.path.getmtime(db.database)

    dao = DaoFile()
    dao.add_contact(name, phone)

    last_modified = os.path.getmtime(db.database)
    assert penultimate_modification < last_modified

def teste_show_contacts():
    dao = ConfigDaoFile()
    obj_list = dao.list_of_contacts()

    assert isinstance(obj_list, list)

    for obj in obj_list:
        assert isinstance(obj, Contact)

def test_search_for_contact():
    dao = DaoFile()

    name = "fulano de tal"
    list_contacts = dao.search_for_contact(name)

    assert isinstance(list_contacts, list)

    if list_contacts:
        for contact in list_contacts:
            assert isinstance(contact, Contact)
    else:
        print("  A LISTA TÁ VAZIA")

def test_edit_contact():
    contact = Contact("fulano de tal", 99999)
    new_name = "robinho jr"
    new_phone = 7

    dao = DaoFile()
    dao.edit_contact(contact,new_name, new_phone)

    updated_contact = Contact(new_name, new_phone)

    config_dao = ConfigDaoFile()
    validator = config_dao.check_if_a_contact_exists(updated_contact)

    assert validator

def test_delete_contact():
    contact = Contact("fulano de tal", 99999)
    dao = DaoFile()

    return_message = dao.delete_contact(99999)
    assert return_message == "Contato removido da agenda."

    config_dao = ConfigDaoFile()
    assert not config_dao.check_if_a_contact_exists(contact)

def test_all_numbers_of_a_person():
    name = "robinho jr"
    dao = DaoFile()

    numbers_of_person = dao.all_numbers_of_a_person(name)

    assert isinstance(numbers_of_person, list)
    for dictionary in numbers_of_person:
        assert name in dictionary.get("name")

def test_return_linked_dictionary_number():
    number = 999
    dao = DaoFile()

    dictionary = dao.return_linked_dictionary_number(number)

    assert isinstance(dictionary, dict)
    assert number in dictionary.values()