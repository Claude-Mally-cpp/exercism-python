"""Exercism Rotational cipher module."""

LATIN_ALPHABET = 'abcdefghijklmnopqrstuvwxyz'
LATIN_ALPHABET_LEN = len(LATIN_ALPHABET)

def get_rotated_alphabet(key: int) -> int:
    """Return rotated alphabet from key."""
    beginning = LATIN_ALPHABET[key : ]
    ending    = LATIN_ALPHABET[ : key]
    rotated_alphabet = beginning + ending
    rotated_len = len(rotated_alphabet)

    if rotated_len != LATIN_ALPHABET_LEN:
        print(
            f'rot={rotated_alphabet}. '
            f'len={rotated_len}.\n'
            f'beginning={beginning}, len={len(beginning)}.\n'
            f'ending={ending}, len={len(ending)}.'
        )
        raise ValueError(
            f'rotated alphabet len={len(rotated_alphabet)} not {LATIN_ALPHABET_LEN}'
        )

    return rotated_alphabet

def rotate(text: str, key: int) -> str:
    """Rotate text using ROT{key}."""
    if key != 0:
        key %= LATIN_ALPHABET_LEN

    # Build rotated alphabet for lookup.
    rotated_alphabet = get_rotated_alphabet(key)

    cipher_text = ''
    for code_point in text:
        if code_point.isalpha():
            alpha_index = LATIN_ALPHABET.index(code_point.lower())

            is_lowercase = code_point in LATIN_ALPHABET
            if is_lowercase:
                 # lowercase
                 cipher_text += rotated_alphabet[alpha_index]
            else:
                 # Uppercase
                 cipher_text += rotated_alphabet[alpha_index].upper()
        else:
            # Non alphabetic
            cipher_text += code_point

    return cipher_text
