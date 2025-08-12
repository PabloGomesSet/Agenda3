import os
from Agenda3.config.config_database_file import ConfigDataBaseFile


def test_create_file():
    ConfigDataBaseFile()
    assert os.path.exists("database.json")


def test_get_database_name():
    db = ConfigDataBaseFile()
    name = db._get_database_name()

    assert name  == os.path.join(os.path.dirname(__file__),"..",".." "database.json")