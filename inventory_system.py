
import json
from datetime import datetime


stock_data = {}


def add_item(item="default", qty=0, logs=None):

    if logs is None:
        logs = []

    if not isinstance(item, str) or not isinstance(qty, int):
        # A more robust solution would raise an exception or log the error
        return

    if not item:
        return

    stock_data[item] = stock_data.get(item, 0) + qty
    # Using a modern f-string for cleaner formatting (Pylint C0209 fix)
    logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item, qty):
    # Fix for bare except (Bandit B110, Flake8 E722, Pylint W0702)
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except KeyError:
        print(f"Warning: Attempted to remove {qty} of {item}, but item not found.")


def get_qty(item):
    return stock_data.get(item, 0)


def load_data(file="inventory.json"):
    
    global stock_data
    # Fix for resource management (Pylint R1732) and encoding (W1514)
    try:
        with open(file, "r", encoding='utf-8') as f:
            stock_data = json.loads(f.read())
    except FileNotFoundError:
        print(f"File {file} not found. Starting with empty inventory.")
    except json.JSONDecodeError:
        print(f"Error decoding JSON from {file}. Starting with empty inventory.")


def save_data(file="inventory.json"):

    # Fix for resource management (Pylint R1732) and encoding (W1514)
    with open(file, "w", encoding='utf-8') as f:
        f.write(json.dumps(stock_data, indent=4))


def print_data():
    print("Items Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold=5):
    result = []
    for item, qty in stock_data.items():
        if qty < threshold:
            result.append(item)
    return result


def main():
    # Renamed functions to snake_case (Pylint C0103 fix)
    # and removed the dangerous eval() call (Bandit B307 fix)
    add_item("apple", 10)
    add_item("banana", -2)
    remove_item("apple", 3)
    remove_item("orange", 1)

    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())
    save_data()
    
    global stock_data
    stock_data = {} 
    load_data()
    
    print_data()
    print('eval replacement: Program execution finished safely.')

if __name__ == '__main__':
    main()