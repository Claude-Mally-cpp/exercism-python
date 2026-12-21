"""
Provides functions to calculate the number of grains of wheat on a chessboard.

The number of grains doubles on each square, starting with one grain on the
first square. The first square has 1 grain, the second square has 2 grains,
the third square has 4 grains, and so on, up to the 64th square.
"""

FIRST_SQUARE = 1
LAST_SQUARE = 64

def square(number: int):
    """
    Return the number of grains in square number in [1,64].

    :param number: The square number to calculate grains for.
    :return: The number of grains in the specified square.
    """
    if not FIRST_SQUARE <= number <= LAST_SQUARE:
        raise ValueError(
            f"square must be between {FIRST_SQUARE} and {LAST_SQUARE}"
        )
    return 2 ** (number-1)


def total():
    """
    Return the total number of grains on the chessboard.

    :return: The total number of grains on the chessboard.
    """
    total = 0
    for number in range(FIRST_SQUARE, LAST_SQUARE + 1):
        total += square(number)
    return total
