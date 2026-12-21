"""Module for checking if a number is an Armstrong number."""
def is_armstrong_number(number: int):
    """Check if a number is an Armstrong number."""
    number_as_string = f"{number}"
    digit_count = len(number_as_string)

    total = 0
    for code_point in number_as_string:
        digit = int(code_point)
        total += digit ** digit_count

    return total == number
