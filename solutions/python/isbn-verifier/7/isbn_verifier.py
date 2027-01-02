"""Verify ISBN-10 strings with or without hyphens."""

SPECIAL_LAST_DIGIT  = 'X'


def is_valid_isbn10_checksum(digits: list[int]) -> bool:
    """
    Verify checksum validity.

    (d₁ * 10 + d₂ * 9 + d₃ * 8 + d₄ * 7 + d₅ * 6 +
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
    isbn = isbn.replace('-', '')

    isbn_length_no_dash = 10
    if len(isbn) != isbn_length_no_dash:
        return False

    if special_ending := isbn.endswith(SPECIAL_LAST_DIGIT):
        isbn = isbn.removesuffix(SPECIAL_LAST_DIGIT)

    if not all('0' <= code_point <= '9' for code_point in isbn):
        return False
    digits = [int(code_point) for code_point in isbn]

    if special_ending:
        digits.append(10)

    return is_valid_isbn10_checksum(digits)
