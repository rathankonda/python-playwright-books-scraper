
import csv
import json

from openpyxl import load_workbook

from exporters import (
    export_to_csv,
    export_to_json,
    export_to_excel
)


def sample_books():
    return [
        {
            "Book title": "Test Book 1",
            "Book link": "https://example.com/book1",
            "Book price": 25.50,
            "Image url": "https://example.com/image1.jpg",
            "Rating": 5,
            "Availability": "In stock"
        },
        {
            "Book title": "Test Book 2",
            "Book link": "https://example.com/book2",
            "Book price": 30.00,
            "Image url": "https://example.com/image2.jpg",
            "Rating": 4,
            "Availability": "In stock"
        }
    ]


def test_export_to_csv(tmp_path):
    books = sample_books()
    file_path = tmp_path / "books.csv"

    export_to_csv(books, str(file_path))

    assert file_path.exists()

    with open(file_path, "r", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 2
    assert rows[0]["Book title"] == "Test Book 1"


def test_export_to_json(tmp_path):
    books = sample_books()
    file_path = tmp_path / "books.json"

    export_to_json(books, str(file_path))

    assert file_path.exists()

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert len(data) == 2
    assert data[0]["Book title"] == "Test Book 1"


def test_export_to_excel(tmp_path):
    books = sample_books()
    file_path = tmp_path / "books.xlsx"

    export_to_excel(books, str(file_path))

    assert file_path.exists()

    workbook = load_workbook(file_path)
    sheet = workbook.active

    assert sheet.max_row == 3
    assert sheet["A2"].value == "Test Book 1"
    assert sheet["A3"].value == "Test Book 2"

    workbook.close()
