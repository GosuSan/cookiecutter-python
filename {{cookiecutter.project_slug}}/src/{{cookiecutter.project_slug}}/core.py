import yaml
import logging
import logging.config
from pathlib import Path

# setup logging
with open("logging.yaml", "r") as f:
    logging.config.dictConfig(yaml.safe_load(f))
    log = logging.getLogger(__name__)

class {{cookiecutter.main_class}}:
    def __init__(self, config: Path):
        self.cfg = self.load_config(config)
        log.info(f"{type(self).__name__} initialized")

    @staticmethod
    def load_config(path: Path) -> dict:
        with open(path, "r") as f:
            return yaml.safe_load(f)

    def run(self, name: str = "world") -> None:
        log.info("Saying hello to %s", name)
        print(f"Hello, {name}!")
