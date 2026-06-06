"""Logger configuration module."""

import logging
from src.config import Config

try:
    from tglogging import TelegramLogHandler
    TELEGRAM_LOGGING_AVAILABLE = True
except ImportError:
    TELEGRAM_LOGGING_AVAILABLE = False


def setup_logger(name: str = None) -> logging.Logger:
    """Setup and return a configured logger.

    Args:
        name: Logger name. Defaults to __name__

    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)

    if logger.hasHandlers():
        return logger

    handlers = [
        logging.StreamHandler(),
    ]

    if TELEGRAM_LOGGING_AVAILABLE and Config.BOT_TOKEN and Config.LOG_CH:
        handlers.insert(
            0,
            TelegramLogHandler(
                token=Config.BOT_TOKEN,
                log_chat_id=Config.LOG_CH,
                update_interval=2,
                minimum_lines=1,
                pending_logs=200000,
            ),
        )

    logging.basicConfig(
        level=Config.LOG_LEVEL,
        format=Config.LOG_FORMAT,
        datefmt=Config.LOG_DATE_FORMAT,
        handlers=handlers,
    )

    return logger
