class Contact:
    def __init__(self, name, phone: int):
        self.name = name
        self.phone = phone

    def convert_contact_to_dictionary(self):
        return {"name": self.name,
                "phone": self.phone}