
import csv
import json
import logging

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font


FIELD_NAMES = [
    "Book title",
    "Book link",
    "Book price",
    "Image url",
    "Rating",
    "Availability"
]


def export_to_csv(books, filename="output/books.csv"):
    try:
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(
                csvfile,
                fieldnames=FIELD_NAMES
            )
            writer.writeheader()
            writer.writerows(books)

    except (OSError, csv.Error):
        raise

    logging.info(f"Successfully exported {len(books)} books to {filename}")


def export_to_json(books, filename="output/books.json"):
    try:
        with open(filename, "w", encoding="utf-8") as jsonfile:
            json.dump(
                books,
                jsonfile,
                ensure_ascii=False,
                indent=4
            )

    except (OSError, TypeError, ValueError):
        raise

    print(f"Successfully exported {len(books)} books to {filename}")


def bold_header_row(sheet):
    for cell in sheet[1]:
        cell.font = Font(bold=True)


def freeze_and_filter(sheet):
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions


def auto_size_columns(sheet):
    for column in sheet.columns:
        max_length = 0
        column_letter = column[0].column_letter

        for cell in column:
            if cell.value:
                length = len(str(cell.value))
                max_length = max(max_length, length)

        sheet.column_dimensions[column_letter].width = min(
            max_length + 2, 50
        )


def wrap_all_cells(sheet):
    for row in sheet.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(
                wrap_text=True,
                vertical="top"
            )


def format_excel_sheet(sheet):
    auto_size_columns(sheet)
    wrap_all_cells(sheet)
    bold_header_row(sheet)
    freeze_and_filter(sheet)


def export_to_excel(books, filename="output/books.xlsx"):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Books Data"

    sheet.append(FIELD_NAMES)

    for book in books:
        sheet.append([
            book["Book title"],
            book["Book link"],
            book["Book price"],
            book["Image url"],
            book["Rating"],
            book["Availability"]
        ])

    format_excel_sheet(sheet)

    try:
        workbook.save(filename)
    except (OSError, TypeError, ValueError):
        raise

    logging.info(f"Successfully exported {len(books)} books to {filename}")


def export_all(books):
    export_to_csv(books)
    export_to_json(books)
    export_to_excel(books)
