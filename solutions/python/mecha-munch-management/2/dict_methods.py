"""Manage shopping carts, recipes, and store inventory."""

from collections.abc import Iterable

type Recipe = dict[str, int]
type RecipeIdeas = dict[str, Recipe]
type Cart = dict[str, int]
type AisleMapping = dict[str, list[str | bool]]
type FulfillmentCart = dict[str, list[int | str | bool]]
type StoreInventory = dict[str, list[int | str | bool]]

OUT_OF_STOCK_MARKER = 'Out of Stock'


def add_item(
    current_cart: Cart,
    items_to_add: Iterable[str]
) -> Cart:
    """Add items to shopping cart.

    Update the cart in place.

    Parameters:
        current_cart (dict): The current shopping cart.
        items_to_add (iterable): The items to add to the cart.

    Returns:
        dict: The updated user cart dictionary.
    """
    for item in items_to_add:
        current_cart[item] = current_cart.get(item, 0) + 1

    return current_cart


def read_notes(notes: Iterable[str]) -> Cart:
    """Create user cart from an iterable notes entry.

    Parameters:
        notes (iterable): Group of items to add to cart.

    Returns:
        dict: A user shopping cart dictionary.
    """
    return dict.fromkeys(notes, 1)


def update_recipes(
    ideas: RecipeIdeas,
    recipe_updates: Iterable[tuple[str, Recipe]]
) -> RecipeIdeas:
    """Update the recipe ideas dictionary in place.

    Parameters:
        ideas (dict): The "recipe ideas" dict.
        recipe_updates (iterable): Updates for the ideas section.

    Returns:
        dict: The updated "recipe ideas" dict.
    """
    ideas.update(recipe_updates)
    return ideas


def sort_entries(cart: Cart) -> Cart:
    """Sort a user's shopping cart in alphabetical order.

    Parameters:
        cart (dict): A user's shopping cart dictionary.

    Returns:
        dict: A user's shopping cart sorted in alphabetical order.
    """
    return dict(sorted(cart.items()))


def send_to_store(cart: Cart, aisle_mapping: AisleMapping) -> FulfillmentCart:
    """Combine user's order to aisle and refrigeration information.

    Parameters:
        cart (dict): The user's shopping cart dictionary.
        aisle_mapping (dict): The aisle and refrigeration information dictionary.

    Returns:
        dict: The fulfillment dictionary ready to send to store.
    """
    fulfillment_cart: FulfillmentCart = {}
    for name, quantity in cart.items():
        # Find name in aisle_mapping
        if (mapping := aisle_mapping.get(name)) is None:
            raise ValueError(
                f'Can not find {name} in aisle_mapping! len={len(aisle_mapping)}'
            )
        aisle, needs_refrigeration = mapping
        fulfillment_cart[name] = [quantity, aisle, needs_refrigeration]

    return dict(sorted(fulfillment_cart.items(), reverse=True))


def update_store_inventory(
    fulfillment_cart: FulfillmentCart,
    store_inventory: StoreInventory
) -> StoreInventory:
    """Update store inventory levels with user order.

    Return an updated copy of the inventory.

    Parameters:
        fulfillment_cart (FulfillmentCart): The fulfillment cart to send to store.
        store_inventory (StoreInventory): The stores available inventory.

    Returns:
        StoreInventory: The store_inventory updated.
    """
    updated_inventory = store_inventory.copy()
    for item_name, fulfillment in fulfillment_cart.items():

        # Get and validate fulfillment key and value
        if len(fulfillment) != 3:
            raise ValueError(f'len(fulfillment)={len(fulfillment)} unexpected')
        fulfillment_qty = fulfillment[0]
        if not isinstance(fulfillment_qty, int):
            raise TypeError(f'fulfillment_qty={fulfillment_qty} not an int')

        # Get inventory entry
        if (inventory_value := updated_inventory.get(item_name)) is None:
            raise ValueError(f'{item_name} not in store inventory')
        inventory_qty = inventory_value[0]

        # Validate inventory stock
        if isinstance(inventory_qty, int):
            inventory_updated_row = inventory_value.copy()

            remaining = inventory_qty - fulfillment_qty
            if remaining > 0:
                new_quantity = remaining
            else:
                new_quantity = OUT_OF_STOCK_MARKER

            inventory_updated_row[0] = new_quantity
            updated_inventory[item_name] = inventory_updated_row

    return updated_inventory
