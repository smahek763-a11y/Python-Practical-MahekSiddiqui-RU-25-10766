
import math
from datetime import datetime

# Calculate discount
def calculate_discount(amount):
    if amount >= 5000:
        return amount * 0.15
    elif amount >= 2000:
        return amount * 0.10
    elif amount >= 1000:
        return amount * 0.05
    else:
        return 0

# Calculate GST
def calculate_gst(amount):
    return amount * 0.18

# Generate invoice
def generate_invoice(cart, inventory):
    subtotal = 0

    print("\n========== RETAIL INVOICE ==========")
    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("------------------------------------")
    print("Item\tQty\tPrice\tTotal")

    for item in cart:
        name = item["name"]
        qty = item["quantity"]
        price = inventory[name]["price"]
        total = qty * price

        subtotal += total
        print(name, "\t", qty, "\t", price, "\t", total)

    discount = calculate_discount(subtotal)
    taxable_amount = subtotal - discount
    gst = calculate_gst(taxable_amount)
    grand_total = taxable_amount + gst

    print("------------------------------------")
    print("Subtotal:", subtotal)
    print("Discount:", discount)
    print("GST (18%):", round(gst, 2))
    print("Grand Total:", round(grand_total, 2))
    print("====================================")
