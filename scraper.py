
import logging
import time

from playwright.sync_api import sync_playwright
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from urllib.parse import urljoin

from validators import validate_book, normalize_book


def navigate_with_retry(page, url, max_attempts=3):

    for attempt in range(1, max_attempts + 1):

        try:
            page.goto(
                url,
                timeout=20000,
                wait_until="domcontentloaded",
                
            )

            logging.info("Successfully navigated to %s", url)
            return

        except PlaywrightTimeoutError:

            logging.warning(
                "Navigation timeout for %s. Attempt %s of %s",
                url,
                attempt,
                max_attempts
            )

            if attempt == max_attempts:
                raise

            time.sleep(2)


def scrape_books(logger):

    books = []
    seen_urls = set()
    page_number = 0
    browser = None

    logger.info("Starting book scraping process")

    with sync_playwright() as p:

        try:
            browser = p.chromium.launch(headless=True)

            page = browser.new_page()

            page.set_default_timeout(10000)
            page.set_default_navigation_timeout(15000)

            navigate_with_retry(
                page,
                "https://books.toscrape.com/"
            )

            logger.info("Website title: %s", page.title())

            while True:

                products = page.locator(
                    "article.product_pod"
                ).all()

                page_number += 1

                logger.info(
                    "Scraping page number: %s",
                    page_number
                )

                for product in products:

                    try:
                        book_title = product.locator("h3 a")

                        title = book_title.get_attribute("title")

                        product_url = book_title.get_attribute("href")
                        product_url = urljoin(page.url, product_url)

                        price = product.locator(
                            "p.price_color"
                        ).inner_text().strip()

                        img_url = product.locator(
                            ".image_container img"
                        ).get_attribute("src")

                        img_url = urljoin(page.url, img_url)

                        rating = product.locator(
                            "p.star-rating"
                        ).get_attribute("class")

                        rating = rating.split()[-1]

                        availability = product.locator(
                            "p.instock"
                        ).inner_text().strip()

                        if product_url in seen_urls:
                            logger.warning(
                                "Duplicate book found: %s",
                                product_url
                            )
                            continue

                        seen_urls.add(product_url)

                        book = {
                            "Book title": title,
                            "Book link": product_url,
                            "Book price": price,
                            "Image url": img_url,
                            "Rating": rating,
                            "Availability": availability
                        }

                        is_valid, message = validate_book(book)

                        if not is_valid:
                            logger.warning(
                                "Invalid book: %s - %s",
                                title,
                                message
                            )
                            continue

                        book = normalize_book(book)

                        books.append(book)

                    except Exception:
                        logger.exception(
                            "Error extracting a book on page %s",
                            page_number
                        )

                logger.info(
                    "Successfully collected %s books so far",
                    len(books)
                )

                next_button = page.locator("li.next a")

                if next_button.count() == 0:
                    logger.info("No more pages available")
                    break

                next_url = next_button.get_attribute("href")
                next_url = urljoin(page.url, next_url)

                navigate_with_retry(page, next_url)

            logger.info(
                "Scraping completed. Total valid books: %s",
                len(books)
            )

            return books

        except Exception:
            logger.exception("Scraping process failed")
            raise

        finally:
            if browser is not None:
                browser.close()
                logger.info("Browser closed")
