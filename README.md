# Books Scraper — Python & Playwright

## Project Overview

A modular web scraping application built using Python and Playwright to extract book information from [Books to Scrape](https://books.toscrape.com/).

The application scrapes book details across multiple pages, validates and normalizes records, and exports the collected data into CSV, JSON and Excel formats.

## Features

- Scrapes book titles, prices, product URLs, image URLs, ratings and availability.
- Handles pagination across multiple pages.
- Uses retry logic for navigation timeouts.
- Detects duplicate book records.
- Validates and normalizes extracted data.
- Exports data into CSV, JSON and Excel formats.
- Applies Excel formatting, filters and frozen headers.
- Maintains application logs.
- Includes automated tests using pytest.

## Tech Stack

- Python
- Playwright
- openpyxl
- CSV and JSON
- pytest

## Project Structure

```text
project1/
│
├── tests/
│   ├── test_validators.py
│   ├── test_exporters.py
│   └── test_integration.py
│
├── output/
├── logs/
│
├── main.py
├── scraper.py
├── validators.py
├── exporters.py
├── logger_config.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/rathankonda/python-playwright-books-scraper
cd project1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Install the Playwright Chromium browser:

```bash
python -m playwright install chromium
```

## Run the Application

```bash
python main.py
```

The application exports the scraped data into:

- `output/books.csv`
- `output/books.json`
- `output/books.xlsx`

Application logs are stored in `logs/scraping.log`.

## Run Automated Tests

Run all tests:

```bash
python -m pytest -v
```
## Project Screenshots

### Successful Scraping Output
![Terminal Output](screenshots/terminal_output.png)

### Excel Export
![Excel Output](screenshots/excel_output.png)

## Test Coverage

The automated tests cover:

- Book data validation.
- Data normalization.
- CSV export.
- JSON export.
- Excel export.
- End-to-end data processing and export workflow.

## Project Result

Successfully scraped and exported 1,000 book records from Books to Scrape.

## Author

Konda Rathan

GitHub: https://github.com/rathankonda