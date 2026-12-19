"""Leap year test function."""

def leap_year(year):
    """
    Predicate returning True when year is a leap year, False otherwise.

        Argument:
        int year

        Return
            True when year is a leap year, false otherwise.

    """
    if (year % 4) != 0:
        return False

    if (year % 100) == 0:
        return (year % 400) == 0

    return True
