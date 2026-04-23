import sys

def parse_args(args: list[str]) -> dict[str: int]:
    inventory: dict[str: int] = {}

    for arg in args:
        if ":" not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue
        item, n_str = arg.split(":")
        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue
        try:
            qty = int(n_str)
        except ValueError as e:
            print(f"Quantity error for'{item}': {e}")
            continue
        inventory[item] = qty
    return inventory

if __name__ == "__main__":
    print("=== Inventory System Analysis ===")

    inventory = parse_args(sys.argv[1:])
    print(f"Got inventory: {inventory}")

    item_list: list[str] = list(inventory.keys())
    print(f"Item list: {item_list}")

    total_qty: int = 0
    for i in inventory.values():
        total_qty += i
    print(f"Total quantity of the {len(list(inventory.values()))} "
          f"items: {total_qty}")

    for item in inventory:
        print(f"Item {item} represents "
              f"{round((inventory[item] / total_qty) * 100, 1)}%")

    most_abundant: str = ""
    most_qty: int = -1
    for item in inventory:
        if inventory[item] > most_qty:
            most_abundant = item
            most_qty = inventory[item]
    print(f"Item most abundant: {most_abundant} with quantity {most_qty}")

    least_abundant: str = ""
    least_qty: int = 0
    for item in inventory:
        if (least_abundant == "" or inventory[item] < least_qty):
            least_qty = inventory[item]
            least_abundant = item
        elif least_qty == inventory[item]:
            continue
    print(f"Item least abundant: {least_abundant} with quantity {least_qty}")

    inventory["magic_item"] = 1
    print(f"Updated inventory: {inventory}")
