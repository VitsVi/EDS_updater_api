import os
from pathlib import Path
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    secret_token: str
    upload_dir: Path = Path("uploads")
    script_path: Path = Path("scripts/run.sh")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # создаём папки, если их нет
        if not self.upload_dir.exists():
            self.upload_dir.mkdir(parents=True, exist_ok=True)
        if not self.script_path.parent.exists():
            self.script_path.parent.mkdir(parents=True, exist_ok=True)

settings = Settings()
