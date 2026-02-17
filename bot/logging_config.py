from loguru import logger
import sys
from pathlib import Path

LOG_FILE = Path("trading_bot.log")

logger.remove()

logger.add(
    sys.stdout,
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
)

logger.add(
    LOG_FILE,
    rotation="5 MB",
    retention="10 days",
    level="DEBUG"
)
