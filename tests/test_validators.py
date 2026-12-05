
from validators import validate_book, normalize_book


def valid_book():
    return {
        "Book title": "Test Book",
        "Book link": "https://books.toscrape.com/catalogue/test-book_1/index.html",
        "Book price": "£25.50",
        "Image url": "https://books.toscrape.com/media/test.jpg",
        "Rating": "Five",
        "Availability": "In stock (22 available)"
    }


def test_valid_book():
    book = valid_book()

    is_valid, message = validate_book(book)

    assert is_valid is True
    assert message == "Valid book record"


def test_invalid_product_url():
    book = valid_book()
    book["Book link"] = "not-a-url"

    is_valid, message = validate_book(book)

    assert is_valid is False
    assert message == "Invalid product URL"


def test_invalid_price():
    book = valid_book()
    book["Book price"] = "£abc"

    is_valid, message = validate_book(book)

    assert is_valid is False
    assert message == "Price must contain a valid number"


def test_invalid_rating():
    book = valid_book()
    book["Rating"] = "Six"

    is_valid, message = validate_book(book)

    assert is_valid is False
    assert message == "Invalid book rating"


def test_normalize_book():
    book = valid_book()

    normalized = normalize_book(book)

    assert normalized["Book title"] == "Test Book"
    assert normalized["Book price"] == 25.50
    assert normalized["Rating"] == 5


