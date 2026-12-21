"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number: int):
    """Create a list containing the current and next two round numbers.

    Parameters:
        number (int): The current round number.

    Returns:
        list: The current round number and the two that follow.
    """
    return [number, number + 1, number + 2]

def concatenate_rounds(rounds_1: list, rounds_2: list):
    """Concatenate two lists of round numbers.

    Parameters:
        rounds_1 (list): The first rounds played.
        rounds_2 (list): The second group of rounds played.

    Returns:
        list:  All rounds played.
    """
    return rounds_1 + rounds_2

def list_contains_round(rounds: list, number: int):
    """Check if the list of rounds contains the specified number.

    Parameters:
        rounds (list): The rounds played.
        number (int): The round number.

    Returns:
        bool: Was the round played?
    """
    return number in rounds


def card_average(hand: list):
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """
    if len(hand) == 0:
        # Empty hand returns 0.0 as the average.
        return 0.0

    sum_of_hand = sum(hand)
    average_card = sum_of_hand / len(hand)
    return average_card


def approx_average_is_average(hand: list):
    """Return if either approximate average equals the calculated average.

    Approximate averages are the average of the first and last card values,
    or the middle card value.

    Parameters:
        hand (list): The cards in the hand.

    Raises:
        ValueError: If the length of the hand is not odd.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """
    if (len(hand) % 2 ) == 0:
        raise ValueError(f"Len = {len(hand)} must be odd")

    sorted_list = sorted(hand)
    middle_index = len(sorted_list) // 2
    middle_value = sorted_list[middle_index]

    first_last_average = (hand[0] + hand[-1]) / 2

    true_average = card_average(hand)

    return true_average in (first_last_average, middle_value)


def average_even_is_average_odd(hand):
    """Return if the average of even-indexed cards equals that of odd-indexed cards.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Are the even and odd averages equal?
    """
    even_indexed_cards = hand[::2]
    odd_indexed_cards = hand[1::2]
    even_average = card_average(even_indexed_cards)
    odd_average = card_average(odd_indexed_cards)
    return even_average == odd_average


def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """
    if hand and hand[-1] == 11:  # Jack is represented by 11
        hand[-1] *= 2

    return hand
