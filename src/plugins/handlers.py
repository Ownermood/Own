"""Event and command handlers for the bot.

Add your bot handlers here.
"""

from pyrogram import Client, filters
from pyrogram.types import Message

from src.logger import setup_logger
from src.messages import Messages

logger = setup_logger(__name__)


@Client.on_message(filters.command("start"))
async def start_handler(client: Client, message: Message) -> None:
    """Handle /start command.

    Args:
        client: Pyrogram client instance
        message: Incoming message
    """
    await message.reply(Messages.START_MSG)
    logger.info(f"Start command from {message.from_user.id}")


@Client.on_message(filters.command("pro"))
async def pro_handler(client: Client, message: Message) -> None:
    """Handle /pro command.

    Args:
        client: Pyrogram client instance
        message: Incoming message
    """
    await message.reply("Processing your request...")
    logger.info(f"Pro command from {message.from_user.id}")
