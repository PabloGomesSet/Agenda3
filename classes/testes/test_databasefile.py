import os.path
from Agenda3.classes.data_base_file import DataBaseFile


def test_read_databasefile():
    read_dbf = DataBaseFile()

    content = read_dbf.read_database()
    assert content == "new file database" or content == [{}]


def test_write_databasefile():
    dbf = DataBaseFile()
    database_content = dbf.read_database()

    penultimate_modification = os.path.getmtime(dbf.database)
    dbf.write_database(database_content)
    last_file_modification = os.path.getmtime(dbf.database)

    # print(f"última modificação{os.path.getmtime(dbf.database):.1f}")
    # print(f"penúltima modificação{last_file_modification:.1f}")

    assert penultimate_modification < last_file_modification