
from logger_config import setup_logging

logger = setup_logging()

logger.info("Scraper started successfully")
logger.warning("This is a warning message")
logger.error("This is an error message")
