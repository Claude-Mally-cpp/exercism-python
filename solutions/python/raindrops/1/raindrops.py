"""Raindrop exercism exercise."""

def convert(number: int):
    """Convert number to raindrop sound string."""
    is_divisible_by_3 = (number % 3) == 0
    is_divisible_by_5 = (number % 5) == 0
    is_divisible_by_7 = (number % 7) == 0
    if not (is_divisible_by_3 or is_divisible_by_5 or is_divisible_by_7):
        return str(number)

    result = ''
    if is_divisible_by_3:
        result += 'Pling'
    if is_divisible_by_5:
        result += "Plang"
    if is_divisible_by_7:
        result += 'Plong'
    return result
