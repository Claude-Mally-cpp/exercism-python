"""Verify ISBN-10 strings with or without hyphens."""


def is_valid_isbn10_checksum(digits: list[int]) -> bool:
    """
    Verify checksum validity.

    d₁ * 10 + d₂ * 9 + d₃ * 8 + d₄ * 7 + d₅ * 6 +
    d₆ * 5 + d₇ * 4 + d₈ * 3 + d₉ * 2 + d₁₀ * 1) mod 11 == 0
    """
    first_coefficient = 10
    checksum_value = sum(
        value * (first_coefficient - index)
        for index, value in enumerate(digits)
    )

    return checksum_value % 11 == 0


def is_valid(isbn: str) -> bool:
    """Verify the validity of isbn argument as an ISBN-10."""
    # Remove hyphens
    isbn = isbn.replace('-', '')

    # 3598215088
    isbn_length_no_dash = 10

    # Validate length
    if len(isbn) != isbn_length_no_dash:
        return False

    # Validate digits '0-9' for all but last position and populate digits
    digits = []
    for index in range(isbn_length_no_dash - 1):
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
