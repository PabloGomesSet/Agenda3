import json
import os.path
from configparser import ConfigParser
from pathlib import Path


class ConfigDataBaseFile:

    def __init__(self):
        self.database_file = Path(self._get_database_name())
        if not self.database_file.exists():
            self._create_file()

    def _create_file(self):
        content = [{"name": "", "phone": ""}]
        with open(self.database_file, 'w') as data_base:
            data_base.write(json.dumps(content))

    def _get_database_name(self):
        config = ConfigParser()
        config.read(os.path.join(os.path.dirname(__file__), "config_ini", "config.ini"))

        db_file = config.get("path", "db_file")

        return os.path.join(os.path.dirname(__file__),"..", db_file)

    def returning_file(self):
        return os.path.abspath(self.database_file)