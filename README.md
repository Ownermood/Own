# MG - Modular Telegram Bot

[![Python](https://img.shields.io/badge/made%20with-Python-blue.svg)](https://www.python.org/)
[![Pyrogram](https://img.shields.io/badge/Pyrogram-2.0.106-blue)](https://docs.pyrogram.org/)

A feature-rich, modular Telegram bot built with [Pyrogram](https://docs.pyrogram.org/) for downloading and extracting content from various sources.

## Features

- 🤖 Modular architecture for easy plugin development
- 📥 Download support for multiple platforms
- 🔐 User authentication and group management
- 📝 Real-time logging to Telegram
- 🐳 Docker support for easy deployment
- ⚙️ Environment-based configuration
- 🚀 Async/await for high performance

## Prerequisites

- Python 3.11+
- Telegram Bot Token
- Telegram API credentials (API_ID and API_HASH)
- FFmpeg (for media processing)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Ownermood/Own.git
cd Own
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
BOT_TOKEN=your_bot_token_here
API_ID=your_api_id_here
API_HASH=your_api_hash_here
AUTH_USERS=user_id1,user_id2
GROUPS=group_id1,group_id2
LOG_CH=log_channel_id
```

### Configuration File

Edit `src/config.py` to customize:
- Download location
- Session directory
- Logging settings
- Bot behavior parameters

## Running the Bot

### Local Development

```bash
python main.py
```

### Using Docker

```bash
docker-compose up --build
```

### VPS Deployment

```bash
# Install dependencies
sudo apt update
sudo apt install -y python3-pip ffmpeg aria2 wget git

# Clone and setup
git clone https://github.com/Ownermood/Own.git
cd Own
pip3 install -r requirements.txt

# Run with screen (background)
screen -S mg-bot
python3 main.py
# Press Ctrl+A then Ctrl+D to detach

# To reattach: screen -r mg-bot
```

## Project Structure

```
Own/
├── src/
│   ├── __init__.py
│   ├── config.py          # Configuration management
│   ├── logger.py          # Logging setup
│   ├── messages.py        # Message templates
│   ├── store.py           # Constants and tokens
│   ├── bot.py             # Main bot client
│   └── plugins/
│       ├── __init__.py
│       └── handlers.py    # Command and event handlers
├── main.py                # Entry point
├── requirements.txt       # Python dependencies
├── runtime.txt           # Python version
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose configuration
├── heroku.yml           # Heroku deployment config
└── README.md            # This file
```

## Available Commands

- `/start` - Check if the bot is alive
- `/pro` - Download from supported platforms (Physics Wallah, Khan GS, Careerwill, etc.)

## Adding Custom Handlers

Add new command handlers in `src/plugins/handlers.py`:

```python
from pyrogram import Client, filters
from pyrogram.types import Message
from src.logger import setup_logger

logger = setup_logger(__name__)

@Client.on_message(filters.command("mycommand"))
async def my_handler(client: Client, message: Message):
    await message.reply("Response")
    logger.info(f"Command executed by {message.from_user.id}")
```

## Deployment

### Heroku

[![Deploy on Heroku](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy?template=https://github.com/Ownermood/Own)

### VPS (Recommended)

See VPS Deployment section above.

## Troubleshooting

### Bot not responding

1. Check if BOT_TOKEN is correct
2. Verify API_ID and API_HASH
3. Check logs: `tail -f logs/bot.log`

### Memory issues

1. Reduce WORKERS in `src/config.py`
2. Increase swap space on VPS
3. Monitor with `htop`

### Download failures

1. Ensure FFmpeg is installed: `ffmpeg -version`
2. Check disk space: `df -h`
3. Verify network connectivity

## License

This project is provided as-is for educational purposes.

## Support

For issues and questions, please open a GitHub issue.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
