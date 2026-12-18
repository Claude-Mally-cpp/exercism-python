"""Save the Bessie the cow python exercise."""

from enum import Enum, auto


class GameStatus(Enum):
    """Enum for SaveTheCow game status."""

    ONGOING = auto()
    WIN = auto()
    LOSE = auto()

class GameOverError(RuntimeError):
    """Exception raised when you try to guess but the game is over.

    message: explanation of the error.

    """

class SaveTheCow:
    """Save Bessie the cow game exercise class."""

    _MINIMUM_SECRET_LENGTH = 1
    _NOT_FOUND_LETTER = "_"
    _NUMBER_OF_GUESSES = 10

    def __init__(self, secret_word: str):
        """
        Construct SaveTheCow.

        Arguments:
            secret_word -- str
        """
        self._game_state = GameStatus.ONGOING
        self.remaining_guesses = SaveTheCow._NUMBER_OF_GUESSES - 1

        if not isinstance(secret_word, str):
            raise TypeError("secret_word is not of type str")

        secret_word_length = len(secret_word)
        if secret_word_length < SaveTheCow._MINIMUM_SECRET_LENGTH:
            raise ValueError(
                f"secret_word = '{secret_word}' length = {secret_word_length} is "
                f"too small: minimum is {SaveTheCow._MINIMUM_SECRET_LENGTH}"
            )

        self._secret_word = secret_word
        self._masked_word = SaveTheCow._NOT_FOUND_LETTER * len(self._secret_word)

        # Verify invariant or raise a ValueError
        if len(self._secret_word) != len(self._masked_word):
            raise ValueError(
                f"Unexpected_len(_masked_word) = {len(self._masked_word)} but "
                f"len(_secret_word) = {len(self._secret_word)}"
            )

    def guess(self, letter):
        """
        Guess if letter is in secret word.

        Argument:
            letter for guess
        """
        # Raise a ValueError when it's not time to take a guess
        if self._game_state != GameStatus.ONGOING:
            # raising a GameOverError
            raise GameOverError("You cannot guess after the game is over.")

        # We have a correct guess when we discover at least one letter
        correct_guess = False

        # For each letter in _secret_word
        for index in range(len(self._secret_word)):

            # Verify correct guess
            good_letter = letter == self._secret_word[index]
            is_hidden = self._masked_word[index] == SaveTheCow._NOT_FOUND_LETTER

            if good_letter and is_hidden:
                correct_guess = True
                self._masked_word = (
                    self._masked_word[:index]
                    + letter
                    + self._masked_word[index + 1:]
                )

        # Verify winning condition
        if  self._masked_word == self._secret_word:
            self._game_state = GameStatus.WIN
            return

        # Incorrect or repeated guess counts as a guess
        if not correct_guess:
            # Verify loosing condition
            if self.remaining_guesses == 0:
                self._game_state = GameStatus.LOSE
                return

            self.remaining_guesses -= 1


    def get_masked_word(self):
        """Return masked word."""
        return self._masked_word

    def get_status(self):
        """Return status."""
        return self._game_state
