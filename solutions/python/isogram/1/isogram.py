"""Module for isogram predicate."""

def is_isogram(phrase: str):
    """Determine isogram nature for phrase."""
    # transform phrase to lowercase
    lower_phrase = phrase.lower()

    # define a set to keep track of discovered letters
    selected_letters = set()
    for code_point in lower_phrase:
        if str.isalpha(code_point):
            if code_point in selected_letters:
                # repeated letter: not an isogram
                return False
            selected_letters.add(code_point)
    return True
