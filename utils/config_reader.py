from configparser import ConfigParser
from pathlib import Path


config = ConfigParser()

config_path = Path(__file__).parent.parent / "config" / "config.ini"

config.read(config_path)


BASE_URL = config["DEFAULT"]["base_url"]
BROWSER = config["DEFAULT"]["browser"]
IMPLICIT_WAIT = int(config["DEFAULT"]["implicit_wait"])
EXPLICIT_WAIT = int(config["DEFAULT"]["explicit_wait"])