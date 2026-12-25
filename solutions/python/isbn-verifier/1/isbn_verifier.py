"""Module for ISBN-10 verification."""

ISBN_10_DASHES_INDEXES= [1, 5, 11]
ISBN_10_DASH = '-'
ISBN_10_DIGIT_COUNT = 10
ISBN_10_CHECKSUM_FIRST_COEFFICIENT = 10
ISBN_10_CHECKSUM_MODULO = 11
ISBN_10_CHECKSUM_AFTER_MODULO = 0

# 3-598-21508-8
ISBN_10_LENGTH_WITH_DASHES = 13

# 3598215088
ISBN_10_LENGTH_NO_DASH = ISBN_10_DIGIT_COUNT

def is_valid_isbn10_checksum(digits: list[int]) -> bool:
    """
    Verify checksum validity.

    d₁ * 10 + d₂ * 9 + d₃ * 8 + d₄ * 7 + d₅ * 6 +
    d₆ * 5 + d₇ * 4 + d₈ * 3 + d₉ * 2 + d₁₀ * 1) mod 11 == 0
    """
    if len(digits) != ISBN_10_DIGIT_COUNT:
        raise ValueError(
            f"This requires {ISBN_10_DIGIT_COUNT} digits but we "
            f"were provided with {digits} so {len(digits)} digits"
        )

    checksum_value = 0
    for index, value in enumerate(digits):
        if 0 <= value <= 10:
            coefficient = (ISBN_10_CHECKSUM_FIRST_COEFFICIENT - index)
            checksum_value += value * coefficient
        else:
            raise ValueError(f'value = {value}')

    return (checksum_value % ISBN_10_CHECKSUM_MODULO) == ISBN_10_CHECKSUM_AFTER_MODULO

def is_digit(digit: str) -> bool:
    """Predicate testing if digit is in [0,9] range."""
    return '0' <= digit <= '9'

def is_valid(isbn: str) -> bool:
    """Verify the validity of isbn argument as an ISBN-10."""
    if len(isbn) == ISBN_10_LENGTH_WITH_DASHES:
        for position in ISBN_10_DASHES_INDEXES:
            if isbn[position] != ISBN_10_DASH:
                return False

        # Remove dashes and keep putative digits
        # 3-598-21508-8
        temp = ''
        for index in [0, 2,3,4, 6,7,8,9,10, 12]:
            temp += isbn[index]
        isbn = temp

    # Validate length
    if len(isbn) != ISBN_10_LENGTH_NO_DASH:
        return False

    # Validate digits '0-9' for all but last position and populate digits
    digits = []
    for index in range(ISBN_10_LENGTH_NO_DASH -1):
        code_point = isbn[index]
        if not is_digit(code_point):
            return False
        digits.append(int(code_point))

    last_digit = isbn[-1].lower()
    if last_digit == 'x':
        digits.append(10)
    else:
        if not is_digit(last_digit):
            return False
        digits.append(int(last_digit))

    if len(digits) != ISBN_10_DIGIT_COUNT:
        return False

    return is_valid_isbn10_checksum(digits)
