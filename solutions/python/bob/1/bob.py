"""Emulate Bob's responses to various phrases."""

# Any question?
RESPONSE_QUESTION = 'Sure.'

# Yell (ALL CAPS)
RESPONSE_YELL = "Whoa, chill out!"

# Yell question (ALL CAPS?)
RESPONSE_YELLED_QUESTION = "Calm down, I know what I'm doing!"

# Whitespaces
RESPONSE_SILENCE = "Fine. Be that way!"

# Response to anything else
RESPONSE_ANYTHING_ELSE = "Whatever."

def response(hey_bob: str):
    """Respond as Bob would to hey_bob."""
    # Trim spaces at the end
    hey_bob = hey_bob.rstrip()

    # Empty check
    if len(hey_bob) == 0:
        return RESPONSE_SILENCE

    is_question = hey_bob[-1] == '?'

    # Empty space check
    is_whitespace = True
    for code_point in hey_bob:
        if not str.isspace(code_point):
            is_whitespace = False

    if is_whitespace:
        return RESPONSE_SILENCE

    # Question check
    is_uppercase = hey_bob.isupper()
    if is_question:
        if  is_uppercase:
            return RESPONSE_YELLED_QUESTION
        elif is_question:
            return RESPONSE_QUESTION
    else:
        # Yelling non question
        if is_uppercase:
            return RESPONSE_YELL

    return RESPONSE_ANYTHING_ELSE
