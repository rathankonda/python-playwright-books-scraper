from decimal import Decimal, InvalidOperation
from urllib.parse import urlparse


def validate_book(book):

    required_fields = [
        "Book title",
        "Book link",
        "Book price",
        "Image url",
        "Rating",
        "Availability"
    ]

    # Check required fields
    for field in required_fields:
        value = book.get(field)

        if not isinstance(value, str) or not value.strip():
            return False, f"Missing or empty field: {field}"

    # Validate product URL
    product_url = urlparse(book["Book link"])

    if product_url.scheme not in ("http", "https") or not product_url.netloc:
        return False, "Invalid product URL"

    # Validate image URL
    image_url = urlparse(book["Image url"])

    if image_url.scheme not in ("http", "https") or not image_url.netloc:
        return False, "Invalid image URL"

    # Validate price
    price = book["Book price"].strip()

    try:
        if not price.startswith("£"):
            return False, "Invalid price format"

        price_value = Decimal(price[1:].strip())

        if not price_value.is_finite() or price_value < 0:
            return False, "Invalid price value"

    except InvalidOperation:
        return False, "Price must contain a valid number"

    # Validate rating
    valid_ratings = {"One", "Two", "Three", "Four", "Five"}

    if book["Rating"] not in valid_ratings:
        return False, "Invalid book rating"

    # Validate availability
    if not book["Availability"].strip().startswith("In stock"):
        return False, "Unexpected availability value"

    return True, "Valid book record"


def normalize_book(book):

    book["Book title"] = book["Book title"].strip()

    book["Book price"] = float(
        book["Book price"].replace("£", "").strip()
    )

    rating_mapping = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    book["Rating"] = rating_mapping[book["Rating"]]
    book["Availability"] = book["Availability"].strip()

    return book