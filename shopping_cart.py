CATALOG = {
    "Electronics": {
        "Smartphone": 699.99,
        "Laptop": 1299.99,
        "Headphones": 199.99
    },
    "Fashion":{
        "T-Shirt": 19.99,
        "Jeans": 49.99,
        "Sneakers": 89.99
    },
    "Home Appliances":{
        "Mop and Bucket": 29.99,
        "Vacuum Cleaner": 149.99,
        "Air Purifier": 199.99
    },
    "Food and Beverages":{
        "Coffee": 9.99,
        "Tea": 4.99,
        "Chocolate": 14.99
    },
    "Books and Stationery":{
        "Novel": 14.99,
        "Notebook": 5.99,
        "Pen Set": 9.99 
    },
    "Skincare and Beauty":{
        "Moisturizer": 149.99,
        "Lipstick": 99.99,
        "Perfume": 199.99,
        "Sunscreen": 499.99,
    },
}

Discounts = [
    (5000, 20),
    (2000, 10),
    (1000, 5),
]

def make_cart():
    return {}

def add_item(cart, name, price, qty=1):
    if qty <= 0:
        print("Quantity must be greater than zero.")
        return
    if name in cart:
        cart[name]["qty"] += qty
    else:
        cart[name] = {"price": price, "qty": qty}
    print(f"Added {qty} x {name} to cart.")
    
def remove_item(cart, name):
    if name in cart:
        del cart[name]
        print(f"Removed {name} from cart.")
    else:
        print(f"{name} not found in cart.")

def get_subtotal(cart):
    return sum(item['price'] * item['qty'] for item in cart.values())

def get_discount(subtotal):
    for threshold, discount in Discounts:
        if subtotal >= threshold:
            return discount
    return 0

def get_total(cart):
    subtotal = get_subtotal(cart)
    discount_percent = get_discount(subtotal)
    discount_amt = subtotal * discount_percent / 100
    total = subtotal - discount_amt
    return subtotal, discount_percent, discount_amt, total

def display_catalog():
    print("Your catalog:")
    for category, details in CATALOG.items():
        print(f"\n [{category}]")
        for name, price in details.items():
            print(f"  {name:<28} ₹{price: >8.2f}")
    print()

def print_cart(cart):
    if not cart:
        print("Your cart is empty.")
        return
    print("Your cart:")
    print(f"  {'Item':<28} {'Qty':>4}  {'Price':>9}  {'Amount':>10}")
    for name, details in cart.items():
        amount = details['price'] * details['qty']
        print(f" {name:<28} {details['qty']:>4}  ₹{details['price']:>8.2f}  ₹{amount:>9.2f}")
    subtotal, discount_percent, discount_amt, total = get_total(cart)
    print(f"\n subtotal: ₹{get_subtotal(cart):.2f}")
    if discount_percent > 0:
        print(f" discount: {discount_percent}%" f" (-₹{discount_amt:.2f})")
    print(f" total: ₹{total:.2f}")
    
LINE  = "─" * 52
DLINE = "═" * 52
    
def print_header(title):
    print(f"\n{DLINE}")
    print(f"  {title}")
    print(DLINE)
    
def print_receipt(cart):
    import datetime
    subtotal, discount_pct, discount_amt, total = get_total(cart)
 
    print_header(" RECEIPT — MINI MALL")
    print(f"  Date : {datetime.datetime.now().strftime('%d %b %Y  %H:%M')}")
    print(f"  {LINE}")
    print_cart(cart)
 
    subtotal, discount_pct, discount_amt, total = get_total(cart)
    print(f"  {'Subtotal':<43} ₹{subtotal:>9.2f}")
    if discount_pct > 0:
        print(f"  {'Discount':<43} -₹{discount_amt:>9.2f} ({discount_pct}%)")
    print(f"  {'Total':<43} ₹{total:>9.2f}")
    print("Thank you for shopping with us!")
    print(f"{DLINE}\n")
    
def choose_item_from_catalog():
    print(CATALOG)
    category = input("Enter category: ")
    if category not in CATALOG:
        print("Invalid category.")
        return None, None
    item = input("Enter item name: ")
    if item not in CATALOG[category]:
        print("Item not found in category.")
        return None, None
    price = CATALOG[category][item]
    return item, price
def choose_item_from_cart(cart):
    item = input("Enter item name to remove: ")
    if item not in cart:
        print("Item not found in cart.")
        return None
    return item
    
def main():
    cart = make_cart()
    
    MENU = {
        "1": "View Catalog",
        "2": "Add Item to Cart",
        "3": "Remove Item from Cart",
        "4": "View Cart",
        "5": "Checkout and Print Receipt",
        "6": "Exit"
    }
    while True:
        print(MENU)
        choice = input("Enter your choice:")
        
        if choice == "1":
            display_catalog()
        elif choice == "2":
            item, price = choose_item_from_catalog()
            if item:
                qty = int(input("Enter the quantity: "))
                add_item(cart, item, price, qty)
        elif choice == "3":
            item = choose_item_from_cart(cart)
            if item:
                remove_item(cart, item)
        elif choice == "4":
            print_cart(cart)
        elif choice == "5":
            print_receipt(cart)
        elif choice == "6":
            print("Exiting. Thank you for visiting!")
            break
        else:
            print("Invalid choice. Please try again.")  

if __name__ == "__main__":
    main()