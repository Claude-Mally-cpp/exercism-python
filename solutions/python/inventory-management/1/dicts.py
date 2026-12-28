"""Functions to keep track and alter inventory."""


def create_inventory(items: list[str]) -> dict[str, int]:
    """Create a dict that tracks the amount (count) of each element on the `items` list.

    Parameters:
        items (list): Items to create an inventory from.

    Returns:
        dict: The inventory dictionary.
    """
    result = {}
    add_items(result, items)
    return result


def add_items(inventory: dict[str, int], items: list[str]) -> dict[str, int]:
    """Add or increment items in inventory using elements from the items `list`.

    Parameters:
        inventory (dict): Dictionary of existing inventory.
        items (list): List of items to update the inventory with.

    Returns:
        dict: The inventory updated with the new items.
    """
    for item in items:
        existing_item = inventory.get(item)
        if existing_item is None:
            inventory[item] = 1
        else:
            inventory[item] = existing_item + 1
    return inventory


def decrement_items(inventory: dict[str, int], items: list[str]) -> dict[str, int]:
    """Decrement items in inventory using elements from the `items` list.

    Parameters:
        inventory (dict): Inventory dictionary.
        items (list): List of items to decrement from the inventory.

    Returns:
        dict: Updated inventory with items decremented.
    """
    for item in items:
        existing_item = inventory.get(item)
        if existing_item is not None and existing_item > 0:
            inventory[item] = existing_item - 1

    return inventory


def remove_item(inventory: dict[str, int], item: str) -> dict[str, int]:
    """Remove item from inventory if it matches `item` string.

    Parameters:
        inventory (dict): Inventory dictionary.
        item (str): Item to remove from the inventory.

    Returns:
        dict: Updated inventory with item removed.
              Current inventory if item does not match.
    """
    existing_item = inventory.get(item)
    if existing_item is not None:
        _ = inventory.pop(item)

    return inventory


def list_inventory(inventory: dict[str, int]) -> list[tuple[str, int]]:
    """Return list with only available (item_name, item_count > 0) pairs in inventory.

    Parameters:
        inventory (dict): An inventory dictionary.

    Returns:
        list[tuple]: List of key, value tuples from the inventory dictionary.
    """
    result = []
    for key, value in  inventory.items():
        if  value > 0:
            result.append((key, value))

    return result
