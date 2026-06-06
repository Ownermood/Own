"""Main bot client module."""

import asyncio
import os
from typing import List

from pyrogram import Client, idle
from pyrogram.types import BotCommand

from src.config import Config
from src.logger import setup_logger
from src.messages import Messages

logger = setup_logger(__name__)

# Command prefixes
PREFIXES = ["/", "~", "?", "!", "."]


class MG(Client):
    """MG - Modular Telegram Bot.

    A feature-rich Telegram bot built with Pyrogram.
    """

    def __init__(self, **kwargs):
        """Initialize the bot.

        Args:
            **kwargs: Additional arguments to pass to Client
        """
        super().__init__(
            name="MG-Bot",
            bot_token=Config.BOT_TOKEN,
            api_id=Config.API_ID,
            api_hash=Config.API_HASH,
            sleep_threshold=Config.SLEEP_THRESHOLD,
            plugins=dict(root="src/plugins"),
            workdir=Config.SESSIONS,
            workers=Config.WORKERS,
            **kwargs,
        )

    async def start_bot(self) -> None:
        """Start the bot and send startup messages."""
        await self.start()
        logger.info("Live log streaming to telegram.")

        bot_info = await self.get_me()
        logger.info(f"<--- @{bot_info.username} Started --->") 

        # Prepare chat IDs (groups + auth users)
        chat_ids: List[int] = []
        for group_id in Config.GROUPS:
            chat_ids.append(group_id)
        for user_id in Config.AUTH_USERS:
            chat_ids.append(user_id)

        # Send startup message
        for chat_id in chat_ids:
            try:
                await self.send_message(chat_id=chat_id, text="**Bot Started! ♾ /pro**")
            except Exception as e:
                logger.warning(f"Failed to send message to {chat_id}: {e}")
                continue

    async def stop_bot(self) -> None:
        """Stop the bot gracefully."""
        await self.stop()
        logger.info("<---Bot Stopped--->") 

    async def run(self) -> None:
        """Run the bot."""
        try:
            await self.start_bot()
            await idle()
        except KeyboardInterrupt:
            logger.info("Bot interrupted by user")
        finally:
            await self.stop_bot()
