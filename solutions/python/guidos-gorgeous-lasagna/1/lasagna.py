"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""

EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2

def bake_time_remaining(elapsed_bake_time: int):
    """Calculate the bake time remaining.

    Args:
        elapsed_bake_time (int): Baking time already elapsed.

    Returns:
        int: The remaining bake time in minutes.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake.
    """
    if elapsed_bake_time >= EXPECTED_BAKE_TIME:
        return 0

    return EXPECTED_BAKE_TIME - elapsed_bake_time

def preparation_time_in_minutes(layers: int):
    """Calculate the lasagna preparation time in minutes given number of layers.

    Args:
        layers (int): Number of layers in lasagna.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake.
    """
    return layers * PREPARATION_TIME


def elapsed_time_in_minutes(number_of_layers: int, elapsed_bake_time: int):
    """Calculate the total time spent preparing and baking the lasagna.

    Args:
        number_of_layers (int): Number of layers in lasagna.
        elapsed_bake_time (int):  Baking time already elapsed in minutes.

    Returns:
        int: Total time spent preparing and cooking the lasagna.
    """
    preparation_tine = preparation_time_in_minutes(number_of_layers)
    return preparation_tine + elapsed_bake_time
