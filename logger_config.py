
import logging
from pathlib import Path


def setup_logging():

    # Create logs folder if it doesn't exist
    log_directory = Path("logs")
    log_directory.mkdir(parents=True, exist_ok=True)

    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(
                log_directory / "scraping.log",
                encoding="utf-8",
                mode="w"
            ),
            logging.StreamHandler()
        ],
        
        
    )

    return logging.getLogger("books_scraper")
