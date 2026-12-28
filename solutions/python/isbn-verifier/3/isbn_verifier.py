"""Module for ISBN-10 verification."""

ISBN_10_CHECKSUM_FIRST_COEFFICIENT = 10
ISBN_10_CHECKSUM_MODULO = 11
ISBN_10_CHECKSUM_AFTER_MODULO = 0

# 3598215088
ISBN_10_LENGTH_NO_DASH = 10


def is_valid_isbn10_checksum(digits: list[int]) -> bool:
    """
    Verify checksum validity.

    d₁ * 10 + d₂ * 9 + d₃ * 8 + d₄ * 7 + d₅ * 6 +
    d₆ * 5 + d₇ * 4 + d₈ * 3 + d₉ * 2 + d₁₀ * 1) mod 11 == 0
    """
    checksum_value = 0
    for index, value in enumerate(digits):
        coefficient = (ISBN_10_CHECKSUM_FIRST_COEFFICIENT - index)
        checksum_value += value * coefficient

    return (checksum_value % ISBN_10_CHECKSUM_MODULO) == ISBN_10_CHECKSUM_AFTER_MODULO


def is_valid(isbn: str) -> bool:
    """Verify the validity of isbn argument as an ISBN-10."""
    # Remove hyphens
    isbn = isbn.replace('-', '')

    # Validate length
    if len(isbn) != ISBN_10_LENGTH_NO_DASH:
        return False

    # Validate digits '0-9' for all but last position and populate digits
    digits = []
    for index in range(ISBN_10_LENGTH_NO_DASH - 1):
        code_point = isbn[index]
        if not code_point.isdigit():
            return False
        digits.append(int(code_point))

    last_digit = isbn[-1]
    if last_digit == 'X':
        digits.append(10)
    else:
        if not last_digit.isdigit():
            return False
        digits.append(int(last_digit))

    return is_valid_isbn10_checksum(digits)
