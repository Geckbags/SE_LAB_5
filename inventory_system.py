"""
Inventory management system for tracking stock items.

This module provides functions to add, remove, load, save,
and query inventory data.
"""
import json
from datetime import datetime

# Global variable
stock_data = {}
def add_item(item="default", qty=0, logs=None):
    """
    Add an item to the inventory.

    Args:
        item: The name of the item to add.
        qty: The quantity to add.
        logs: Optional list to log operations.
    """
    if logs is None:
        logs = []
    if not item:
        return
    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item, qty):
    """
    Remove an item from the inventory.

    Args:
        item: The name of the item to remove.
        qty: The quantity to remove.
    """
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except KeyError:
        pass


def get_qty(item):
    """
    Get the quantity of an item in inventory.

    Args:
        item: The name of the item to query.

    Returns:
        The quantity of the item.
    """
    return stock_data[item]


def load_data(file="inventory.json"):
    """
    Load inventory data from a JSON file.

    Args:
        file: The path to the JSON file to load.

    Returns:
        Dictionary containing the loaded inventory data.
    """
    with open(file, "r", encoding="utf-8") as f:
        return json.loads(f.read())


def save_data(file="inventory.json"):
    """
    Save inventory data to a JSON file.

    Args:
        file: The path to the JSON file to save.
    """
    with open(file, "w", encoding="utf-8") as f:
        f.write(json.dumps(stock_data))


def print_data():
    """
    Print a report of all items in the inventory.
    """
    print("Items Report")
    for item, qty in stock_data.items():
        print(item, "->", qty)


def check_low_items(threshold=5):
    """
    Check for items below a quantity threshold.

    Args:
        threshold: The quantity threshold to check against.

    Returns:
        List of items with quantities below the threshold.
    """
    result = []
    for item, qty in stock_data.items():
        if qty < threshold:
            result.append(item)
    return result


def main():
    """
    Main function to demonstrate inventory system functionality.
    """
    add_item("apple", 10)
    add_item("banana", -2)
    add_item(123, "ten")  # invalid types, no check
    remove_item("apple", 3)
    remove_item("orange", 1)
    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())
    save_data()
    # Note: Removed global usage - load_data now returns data
    # instead of modifying global
    # If you need to update stock_data, use:
    # stock_data.update(load_data())
    print_data()
    # Removed eval() usage for security - use safe alternatives
    # like json.loads or ast.literal_eval


main()
