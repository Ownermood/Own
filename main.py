#!/usr/bin/env python3
"""Main entry point for MG bot."""

import asyncio
import os
import sys

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.config import Config
from src.bot import MG
from src.logger import setup_logger

logger = setup_logger(__name__)


def ensure_directories() -> None:
    """Ensure required directories exist."""
    directories = [Config.DOWNLOAD_LOCATION, Config.SESSIONS, Config.LOGS_DIR]
    for directory in directories:
        if not os.path.isdir(directory):
            os.makedirs(directory, exist_ok=True)
            logger.info(f"Created directory: {directory}")


async def main() -> None:
    """Main entry point."""
    try:
        # Load configuration from environment
        Config.load_from_env()
        
        # Ensure directories exist
        ensure_directories()
        
        # Initialize and run bot
        bot = MG()
        await bot.run()
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
