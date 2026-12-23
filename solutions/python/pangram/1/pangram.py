"""Module with is_pangram(sequence: str) predicate."""

LETTERS_IN_ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
ALPHABET_LENGTH = len(LETTERS_IN_ALPHABET)

def is_pangram(sentence: str):
    """Predicate testing if sentence contains every letter of the alphabet."""
    upper_sentence = sentence.upper()
    discovered_letters = set()
    for code_point in upper_sentence:
        if code_point.isalpha():
            discovered_letters.add(code_point)

    return len(discovered_letters) == ALPHABET_LENGTH
