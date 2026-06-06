"""Configuration module for the bot."""

import os
from typing import List


class Config:
    """Bot configuration class."""

    # Bot credentials
    BOT_TOKEN = os.environ.get("BOT_TOKEN", "8650011438:AAGHlm8Gf_0NOgVLGU0678KTwp1dmw2jUS4")
    API_ID = int(os.environ.get("API_ID", "35190697"))
    API_HASH = os.environ.get("API_HASH", "f5a027b1cae33a1e29875c43f7787678")

    # Directory configuration
    DOWNLOAD_LOCATION = "./downloads"
    SESSIONS = "./sessions"
    LOGS_DIR = "./logs"

    # User configuration
    AUTH_USERS: List[int] = []
    GROUPS: List[int] = []
    LOG_CH: int = 0

    # Client configuration
    SLEEP_THRESHOLD = 120
    WORKERS = 2

    # Logging configuration
    LOG_LEVEL = "INFO"
    LOG_FORMAT = "[%(asctime)s - %(levelname)s] - %(name)s - %(message)s"
    LOG_DATE_FORMAT = "%d-%b-%y %H:%M:%S"

    @classmethod
    def load_from_env(cls) -> None:
        """Load configuration from environment variables."""
        auth_users_str = os.environ.get("AUTH_USERS", "8938138545")
        cls.AUTH_USERS = [int(uid) for uid in auth_users_str.split(",")]

        groups_str = os.environ.get("GROUPS", "-1002075880942")
        cls.GROUPS = [int(gid) for gid in groups_str.split(",")]

        cls.LOG_CH = int(os.environ.get("LOG_CH", "-1002059340064"))
