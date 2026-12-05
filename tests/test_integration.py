
import csv
import json

from openpyxl import load_workbook

from validators import validate_book, normalize_book
from exporters import export_all


def test_complete_data_workflow(tmp_path):
    # Step 1: Create sample book data
    book = {
        "Book title": "  Python Automation  ",
        "Book link": "https://example.com/book",
        "Book price": "£25.50",
        "Image url": "https://example.com/image.jpg",
        "Rating": "Five",
        "Availability": "In stock (22 available)"
    }

    # Step 2: Validate the record
    is_valid, message = validate_book(book)

    assert is_valid is True

    # Step 3: Normalize the record
    normalized_book = normalize_book(book)

    assert normalized_book["Book title"] == "Python Automation"
    assert normalized_book["Book price"] == 25.50
    assert normalized_book["Rating"] == 5

    # Step 4: Export to all three formats
    books = [normalized_book]

    export_to_csv_path = tmp_path / "books.csv"
    export_to_json_path = tmp_path / "books.json"
    export_to_excel_path = tmp_path / "books.xlsx"

    from exporters import (
        export_to_csv,
        export_to_json,
        export_to_excel
    )

    export_to_csv(books, str(export_to_csv_path))
    export_to_json(books, str(export_to_json_path))
    export_to_excel(books, str(export_to_excel_path))

    # Step 5: Verify CSV
    with open(export_to_csv_path, encoding="utf-8") as file:
        csv_data = list(csv.DictReader(file))

    assert len(csv_data) == 1
    assert csv_data[0]["Book title"] == "Python Automation"

    # Step 6: Verify JSON
    with open(export_to_json_path, encoding="utf-8") as file:
        json_data = json.load(file)

    assert len(json_data) == 1
    assert json_data[0]["Rating"] == 5

    # Step 7: Verify Excel
    workbook = load_workbook(export_to_excel_path)
    sheet = workbook.active

    assert sheet.max_row == 2
    assert sheet["A2"].value == "Python Automation"

    workbook.close()
