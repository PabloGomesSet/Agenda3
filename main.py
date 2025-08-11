from argparse import ArgumentParser
from Agenda3.app.dao.dao_file import DaoFile
from Agenda3.app.interfaces.cli.cli import Cli
from Agenda3.classes.contact import Contact
from Agenda3.config.config_dao_file import ConfigDaoFile


def main():
    cli = Cli()

    if cli.args.command == "novo":
        cli.add_contact()

    elif cli.args.command == "listar":
        cli.list_contact()

    elif cli.args.command == 'buscar':
        cli.search_contact()

    elif cli.args.command == "excluir":
        cli.remove_contact()

    elif cli.args.command == "editar":
       cli.edit_contact()

if __name__ == "__main__":
    main()