
from scraper import scrape_books
from exporters import export_all
from logger_config import setup_logging


def main():

    # Initialize logger
    logger = setup_logging()

    logger.info("Books Scraper application started")

    try:
        # Step 1: Scrape books
        books = scrape_books(logger)

        # Step 2: Check scraped data
        if not books:
            logger.warning("No valid books were collected")
            return

        # Step 3: Export data
        export_all(books)

        logger.info(
            "Project completed successfully. Total books: %s",
            len(books)
        )

    except Exception:
        logger.exception("Application failed")
        raise


if __name__ == "__main__":
    main()
