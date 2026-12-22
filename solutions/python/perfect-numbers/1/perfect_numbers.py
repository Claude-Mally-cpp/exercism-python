
def aliquot_sum(number):
    """Return the sum of the positive divisors of a number.

    Arguments:
        number (int): A positive integer.

    Returns:
        int: The sum of the positive divisors of the input integer.
    """
    divisors = [i for i in range(1, number) if number % i == 0]
    return sum(divisors)

def classify(number):
    """
    Classify number according to Nicomachus scheme.

    Arguments:
        number (int) Number to classify

    Returns:
        str: The classification string for number.
    """
    if number <= 0:
        raise ValueError("Classification is only possible for positive integers.")

    sum = aliquot_sum(number)

    if sum == number:
        return "perfect"
    elif sum < number:
        return "deficient"
    else:
        return "abundant"
