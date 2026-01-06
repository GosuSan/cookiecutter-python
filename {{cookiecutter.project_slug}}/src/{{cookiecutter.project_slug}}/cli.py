import argparse
from pathlib import Path
from .core import {{cookiecutter.main_class}}

def main() -> None:
    parser = argparse.ArgumentParser(description="{{cookiecutter.project_description}}")
    parser.add_argument("--config", type=Path, default=Path("config.yaml"))
    parser.add_argument("--name", type=str, default="Fritz")
    args = parser.parse_args()

    mc = {{cookiecutter.main_class}}(config=args.config)
    mc.run(name=args.name)
