from Agenda3.classes.contact import Contact

def test_init():
    name, phone = "pablo",  10
    c = Contact(name, phone)
    assert type(c.name) == str
    assert type(c.phone) == int
    assert isinstance(c, Contact)

def test_convert_contact_to_dictionary():
    name, phone = "pablo", 10
    c = Contact(name, phone)
    dict_contact = c.convert_contact_to_dictionary()
    assert dict_contact["name"] == name
    assert dict_contact["phone"] == phone
    assert isinstance(dict_contact, dict)