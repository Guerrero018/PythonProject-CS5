import json
import time

cart = {}

def func_intr():
    text = """
    The Supermarket Simulator is a Python-based application designed to mimic a virtual shopping experience.
    Users can browse an extensive catalog of products, add items to their shopping cart, and view their cart's contents
    in real-time. Once ready, they can proceed to checkout, where totals are calculated, including taxes and any
    applicable discounts.
    """
    print(text)

def load_catalog():
    try:
        with open('catalog.json', 'r') as file:
            data = json.load(file)
        return data['products']
    except FileNotFoundError:
        print("Catalog file not found")
        return []
    except json.JSONDecodeError:
        print("Error decoding the JSON file")
        return []

def view_catalog():
    products = load_catalog()

    if not products:
        print("No products available.")
        return

    categories = {}
    for product in products:
        category = product['category']
        if category not in categories:
            categories[category] = []
        categories[category].append(product)

    print("WHICH CATEGORY DO YOU CHOOSE?")
    for i, category in enumerate(categories.keys(), 1):
        print(f"{i}. {category}")

    category_choice = int(input("Select a category (1-8): "))

    category_name = list(categories.keys())[category_choice - 1]
    selected_category_products = categories[category_name]

    print(f"\nProducts in {category_name} category:")
    for product in selected_category_products:
        print(f"{product['id']}. {product['name']} - ${product['price']} (Stock: {product['stock']})")

    return selected_category_products


def add_product():
    selected_category_products = view_catalog()
    if not selected_category_products:
        return

    try:
        product_id = int(input("Enter the product number you want to add to your cart: "))
        product = next((p for p in selected_category_products if p['id'] == product_id), None)
        if product:
            quantity = int(input(f"How many {product['name']} would you like to add? "))
            if product['stock'] >= quantity:
                if product_id in cart:
                    cart[product_id]['quantity'] += quantity
                else:
                    cart[product_id] = {
                        'name': product['name'],
                        'price': product['price'],
                        'quantity': quantity
                    }
                print(f"{quantity} x {product['name']} added to your cart.")
            else:
                print(f"Sorry, we only have {product['stock']} in stock.")
        else:
            print("Invalid product number.")
    except ValueError:
        print("Please enter a valid number.")

def view_cart():
    if not cart:
        print("Your shopping cart is empty.")
    else:
        print("Your shopping cart contains:")
        total = 0
        for product_id, details in cart.items():
            product_total = details['price'] * details['quantity']
            total += product_total
            print(f"{details['quantity']} x {details['name']} - ${details['price']} each - Total: ${product_total}")
        print(f"Total cost: ${total:.2f}")

def complete():
    if not cart:
        print("Your cart is empty. Add products to the cart before completing your purchase.")
        return

    print("Proceeding to checkout...")
    total = 0
    for product_id, details in cart.items():
        total += details['price'] * details['quantity']

    print(f"Total amount: ${total:.2f}")

    tax_rate = 0.10  # 10% tax
    total_with_tax = total * (1 + tax_rate)

    print(f"Total with tax: ${total_with_tax:.2f}")
    print("Thank you for your purchase!")

    cart.clear()


def main():
    print(f"Welcom to this supermarket simulator")
    func_intr()
    time.sleep(10)
    while True:
        print("\n")
        print("WHAT DO YOU WANT TO DO?")
        print("1. See Product Catalog")
        print("2. Add Product to Cart")
        print("3. View Shopping Cart")
        print("4. Complete Purchase")
        print("5. Exit")

        choice = input("Select one option (1-5): ")

        if choice == "1":
            view_catalog()
        elif choice == "2":
            add_product()
        elif choice == "3":
            view_cart()
        elif choice == "4":
            complete()
            break;
        elif choice == "5":
            print("Thank you very much for your visit, come back whenever you want!")
            break;
        else:
            print("Non valid option. Choose between 1 to 5")


if __name__ == "__main__":
    main()
