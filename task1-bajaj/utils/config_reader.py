import os
from pathlib import Path

import yaml


class ConfigReader:

    def __init__(self, config_path=None):

        if config_path is None:
            config_path = (
                Path(__file__).resolve().parent.parent
                / "config"
                / "config.yaml"
            )

        self.config_path = Path(config_path)

        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Configuration file not found: "
                f"{self.config_path}"
            )

        with self.config_path.open(
            "r",
            encoding="utf-8"
        ) as file:

            self.config = yaml.safe_load(file)

        self._load_environment_variables()

    def _load_environment_variables(self):

        self.config.setdefault(
            "credentials",
            {}
        )

        self.config["credentials"]["username"] = (
            os.getenv(
                "BAJAJ_USERNAME",
                ""
            )
        )

        self.config["credentials"]["password"] = (
            os.getenv(
                "BAJAJ_PASSWORD",
                ""
            )
        )

        portal_url = os.getenv(
            "BAJAJ_PORTAL_URL"
        )

        if portal_url:
            self.config["portal"]["url"] = (
                portal_url
            )

    def get(self, section, key, default=None):

        return self.config.get(
            section,
            {}
        ).get(
            key,
            default
        )

    def get_section(self, section):

        return self.config.get(
            section,
            {}
        )