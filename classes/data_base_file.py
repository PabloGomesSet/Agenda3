import json
from Agenda3.classes.generic_data_base import GenericDataBase
from Agenda3.config.config_database_file import ConfigDataBaseFile



class DataBaseFile(GenericDataBase):
    def __init__(self):
        super().__init__()
        config_db = ConfigDataBaseFile()
        self.database = config_db.returning_file()

    def read_database(self) -> list[dict]:
        with open(self.database,"r", encoding= "utf-8") as data:
            content: list = json.load(data)

        content.sort(key= lambda key: key["name"])
        return content

    def write_database(self, content: list):
        content.sort(key= lambda key: key["name"])
        with open(self.database, "w", encoding="utf-8") as registering:
            registering.write(json.dumps(content, indent= 5))