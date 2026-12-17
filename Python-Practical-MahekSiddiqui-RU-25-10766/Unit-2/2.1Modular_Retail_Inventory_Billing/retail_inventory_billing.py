
import billing_utils

# Store inventory using nested dictionaries
inventory = {
    1: {"name": "Laptop", "price": 50000, "stock": 5, "category": "Electronics"},
    2: {"name": "Mouse", "price": 500, "stock": 20, "category": "Accessories"},
    3: {"name": "Keyboard", "price": 1200, "stock": 10, "category": "Accessories"},
    4: {"name": "Chair", "price": 3000, "stock": 8, "category": "Furniture"},
    5: {"name": "Table", "price": 4500, "stock": 4, "category": "Furniture"}
}

cart = []
purchased_categories = set()

# Promotional items
promotional_items = {"Laptop", "Keyboard", "Chair"}

while True:
    print("\n===== RETAIL INVENTORY SYSTEM =====")
    print("1. Display Inventory")
    print("2. Purchase Product")
    print("3. View Cart")
    print("4. View Purchased Categories")
    print("5. Generate Invoice")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nID\tName\t\tPrice\tStock")

        for key, value in inventory.items():
            print(key, "\t", value["name"], "\t",
                  value["price"], "\t", value["stock"])

    elif choice == "2":
        product_id = int(input("Enter product ID: "))

        if product_id not in inventory:
            print("Invalid product ID!")
            continue

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be positive!")
            continue

        product = inventory[product_id]

        if quantity > product["stock"]:
            print("Insufficient stock!")
            continue

        product["stock"] -= quantity

        cart.append({
            "name": product["name"],
            "quantity": quantity
        })

        purchased_categories.add(product["category"])

        print("Product added to cart successfully!")

        if product["name"] in promotional_items:
            print("Congratulations! This is a promotional item.")

    elif choice == "3":
        print("\n----- YOUR CART -----")

        if not cart:
            print("Cart is empty.")
        else:
            for item in cart:
                print(item["name"], "- Quantity:", item["quantity"])

    elif choice == "4":
        print("\nUnique Purchased Categories:")
        print(purchased_categories)

        print("\nPromotional Categories:")
        promo_categories = {
            item["category"]
            for item in inventory.values()
            if item["name"] in promotional_items
        }

        print("Purchased promotional categories:",
              purchased_categories.intersection(promo_categories))

    elif choice == "5":
        if not cart:
            print("Cart is empty!")
        else:
            billing_utils.generate_invoice(cart, inventory)

    elif choice == "6":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice! Try again.")
