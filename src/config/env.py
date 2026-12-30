import os
from enum import StrEnum
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Configuration(StrEnum):
    LOCAL = "local"
    TEST = "test"


class Env(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_ignore_empty=True,
        extra="ignore",
        frozen=True,
    )

    configuration: Configuration = Configuration.LOCAL
    secret_key: SecretStr
    admin_email: str | None = None
    admin_password: SecretStr | None = None
    detect_n_plus_one: bool = True


env = Env()


def set_settings_module() -> None:
    # Overwrites, so CONFIGURATION alone decides which settings are used.
    os.environ["DJANGO_SETTINGS_MODULE"] = f"config.settings.{env.configuration}"
