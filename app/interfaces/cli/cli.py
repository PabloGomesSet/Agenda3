from argparse import ArgumentParser
from Agenda3.app.dao.dao_file import DaoFile
from Agenda3.classes.contact import Contact
from Agenda3.config.config_dao_file import ConfigDaoFile


class Cli:
    def __init__(self):
        parser = ArgumentParser()
        self.config_dao = ConfigDaoFile()
        self.dao_file = DaoFile()
        self.subparser = parser.add_subparsers(dest = "command")

        self.new_parser = self.subparser.add_parser("novo")
        self.new_parser.add_argument("--nome", type= str.title)
        self.new_parser.add_argument("--telefone")

        self.remove_parser = self.subparser.add_parser("excluir")
        self.remove_parser.add_argument("--telefone")

        self.edit_parser = self.subparser.add_parser("editar")
        self.edit_parser.add_argument("--nome", type= str.title)
        self.edit_parser.add_argument("--telefone")

        self.search_parser = self.subparser.add_parser("buscar")
        self.search_parser.add_argument("--nome", type= str.title)

        self.subparser.add_parser("listar")

        self.args = parser.parse_args()


    def add_contact(self):
        message_return = self.dao_file.add_contact(self.args.nome, self.args.telefone)
        print(message_return)

    def remove_contact(self):
        return_message = self.dao_file.delete_contact(self.args.telefone)
        print(return_message)

    def edit_contact(self):
        self._validating_edition(self.args.nome, self.args.telefone)

    def list_contact(self):
        self.dao_file.show_contacts()

    def search_contact(self):
        contact_list = self.dao_file.search_for_contact(self.args.nome)

        if contact_list:
            print(f"AQUI ESTÃO TODOS OS NÚMEROS DE {self.args.nome}")
            space = " " *10
            for contact in contact_list:
                print(f"{contact.name} {space} {contact.phone}")
        else:
            print(f"{self.args.nome} não está na sua lista de contatos")

    def _validating_edition(self, nome: str, phone: int):
        contact = Contact(nome, phone)

        if self.config_dao.check_if_a_contact_exists(contact):
            new_name, new_phone = input("NOVO NOME: "), input("NOVO NÚMERO: ")
            self.dao_file.edit_contact(contact, new_name, new_phone)
            print("Edição realizada.")

        else:
            print("Este contato nao existe.")