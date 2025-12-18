def calculate_total_price(cart_items: dict) -> float:
    if not cart_items:
        return 0.0
    total_items = len(cart_items)
    total_price = sum(cart_items.values())
    if total_items > 5:
        total_price *= 0.90 
    return total_price
def main():
    cart_items = {
        'Laptop': 50000,
        'Headphones': 2000,
        'Mouse': 500,
        'Keyboard': 1500
    }
    total = calculate_total_price(cart_items)
    print(f"Total Price: {int(total)}")  
if __name__ == "__main__":
    main()
'''def add_menu_item(menu: list, item: str) -> None:
    if item not in menu:
        menu.append(item)
def remove_menu_item(menu: list, item: str) -> None:
    if item in menu:
        menu.remove(item)
def check_item_availability(menu: list, item: str) -> str:
    if item in menu:
        return f"\"{item} is available\""
    else:
        return f"\"{item} is not available\""
def format_menu(menu: list) -> str:
    formatted_items = [f'"{item}"' for item in menu]
    return f"Updated menu: [{', '.join(formatted_items)}]"
def main():
    initial_menu =["Pizza", "Burger", "Pasta", "Salad"]
    add_item = "Tacos"
    remove_item = "Salad"
    check_item = "Pizza"
    add_menu_item(initial_menu, add_item)
    remove_menu_item(initial_menu, remove_item)
    print(format_menu(initial_menu))
    print(f"Availability: {check_item_availability(initial_menu, check_item)}")
if __name__ == "__main__":
    main()'''
