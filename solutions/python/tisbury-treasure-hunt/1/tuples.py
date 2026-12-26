"""Functions to help Azara and Rui locate pirate treasure."""

type CombinedRecord = tuple[str, str, str, tuple[str, str], str]

def get_coordinate(record: tuple[str, str]):
    """Return coordinate value from a tuple containing the treasure name, and treasure coordinate.

    Parameters:
        record (tuple): A (treasure, coordinate) pair.

    Returns:
        str: The extracted map coordinate.
    """
    _, coordinates = record
    return coordinates


def convert_coordinate(coordinate: str) -> tuple[str, str] | None:
    """Split the given coordinate into tuple containing its individual components.

    Parameters:
        coordinate (str): A string map coordinate.

    Returns:
        tuple: The string coordinate split into its individual components.
    """
    if len(coordinate) != 2:
        # Garbage in, garbage out
        return None

    return (coordinate[0], coordinate[1])

def compare_records(
        azara_record: tuple[str, str],
        rui_record: tuple[str, tuple[str, str], str]
    ) -> bool:
    """Compare two record types and determine if their coordinates match.

    Parameters:
        azara_record (tuple): A (treasure, coordinate) pair.
        rui_record (tuple): A (location, tuple(coordinate_1, coordinate_2), quadrant) trio.

    Returns:
        bool: Do the coordinates match?
    """
    _, raw_coordinates = azara_record
    azara_coordinates = convert_coordinate(raw_coordinates)
    _, rui_coordinates, _ = rui_record
    return azara_coordinates == rui_coordinates


def create_record(
        azara_record: tuple[str, str],
        rui_record: tuple[str, tuple[str, str], str]
    ) -> CombinedRecord | str:
    """Combine the two record types (if possible) and create a combined record group.

    Parameters:
        azara_record (tuple): A (treasure, coordinate) pair.
        rui_record (tuple): A (location, coordinate, quadrant) trio.

    Returns:
        tuple or str: The combined record (if compatible), or the string "not a match" (if incompatible).
    """
    if compare_records(azara_record, rui_record):
        azara_treasure, azara_coordinates = azara_record
        rui_location, rui_coordinates, rui_sector = rui_record
        return (
                azara_treasure,
                azara_coordinates,
                rui_location,
                rui_coordinates,
                rui_sector
                )
    return 'not a match'

def clean_up(combined_record_group: tuple[CombinedRecord, ...]) -> str:
    """Clean up a combined record group into a multi-line string of single records.

    Parameters:
        combined_record_group (tuple): Everything from both participants.

    Returns:
        str: Everything "cleaned", excess coordinates and information are removed.

    Note:
        The return statement is a multi-lined string with items separated by newlines.
        (see HINTS.md for an example).

    """
    result = ''
    for record in combined_record_group:
        treasure, _, location, coordinates, sector = record
        result += str((treasure, location, coordinates, sector)) + '\n'
    return result
