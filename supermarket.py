from datetime import datetime
import os

print("=" * 65)
print("                 WELCOME TO SUPERMARKET")
print("=" * 65)

# Customer details
name = input("Enter your name: ")

# Generate bill number
bill_number = "BILL" + datetime.now().strftime("%Y%m%d%H%M%S")

# Available products
items = {
    "rice": 20,
    "sugar": 30,
    "salt": 20,
    "oil": 110,
    "paneer": 150,
    "maggi": 80,
    "boost": 100,
    "colgate": 85,
    "milk": 40,
    "curd": 50,
    "wheat": 60
}

# Display products
print("\nAvailable Items")
print("-" * 40)

for item, price in items.items():
    print(f"{item.capitalize():<12} Rs {price}")

print("-" * 40)

# Shopping cart
cart = []
totalprice = 0

# Add products
while True:

    choice = input("\nPress 1 to buy item or 2 to generate bill: ")

    if choice == "2":
        break

    elif choice == "1":

        item = input("Enter item name: ").lower()

        if item in items:

            try:
                quantity = int(input("Enter quantity: "))

                if quantity <= 0:
                    print("Quantity must be greater than 0.")
                    continue

                price = items[item]
                item_total = quantity * price

                cart.append({
                    "item": item,
                    "quantity": quantity,
                    "price": price,
                    "total": item_total
                })

                totalprice += item_total

                print(
                    f"{item.capitalize()} added successfully!"
                )
                print(f"Item Total: Rs {item_total}")

            except ValueError:
                print("Please enter a valid quantity.")

        else:
            print("Item not available.")

    else:
        print("Wrong choice. Please enter 1 or 2.")


# Check cart
if len(cart) == 0:

    print("\nNo items purchased.")
    print("Thank you!")

else:

    # Discount
    print("\nDiscount Options")
    print("1. No Discount")
    print("2. 5% Discount")
    print("3. 10% Discount")

    discount_choice = input("Choose discount option: ")

    if discount_choice == "2":
        discount_rate = 5

    elif discount_choice == "3":
        discount_rate = 10

    else:
        discount_rate = 0

    # Calculate discount
    discount = (totalprice * discount_rate) / 100

    amount_after_discount = totalprice - discount

    # GST
    gst_rate = 5
    gst = (amount_after_discount * gst_rate) / 100

    # Final amount
    finalamount = amount_after_discount + gst

    # Current date and time
    current_datetime = datetime.now()
    date_time = current_datetime.strftime("%d-%m-%Y %H:%M:%S")

    # ==========================================================
    # DISPLAY BILL
    # ==========================================================

    print("\n")
    print("=" * 65)
    print("                 PADMAKUMARI SUPERMARKET")
    print("=" * 65)

    print("Location :", "Wanaparthy")
    print("Bill No  :", bill_number)
    print("Customer :", name)
    print("Date     :", date_time)

    print("-" * 65)

    print(
        f"{'S.No':<6}"
        f"{'Item':<15}"
        f"{'Qty':<10}"
        f"{'Price':<12}"
        f"{'Total':<12}"
    )

    print("-" * 65)

    # Display purchased items
    for index, product in enumerate(cart, start=1):

        print(
            f"{index:<6}"
            f"{product['item'].capitalize():<15}"
            f"{product['quantity']:<10}"
            f"Rs {product['price']:<9}"
            f"Rs {product['total']:<10}"
        )

    print("-" * 65)

    print(f"{'Subtotal':>45} : Rs {totalprice:.2f}")

    print(
        f"{'Discount (' + str(discount_rate) + '%)':>45}"
        f" : Rs {discount:.2f}"
    )

    print(
        f"{'Amount After Discount':>45}"
        f" : Rs {amount_after_discount:.2f}"
    )

    print(
        f"{'GST (' + str(gst_rate) + '%)':>45}"
        f" : Rs {gst:.2f}"
    )

    print("-" * 65)

    print(
        f"{'FINAL AMOUNT':>45}"
        f" : Rs {finalamount:.2f}"
    )

    print("=" * 65)
    print("              THANK YOU FOR SHOPPING!")
    print("=" * 65)


    # ==========================================================
    # SAVE BILL AS TEXT FILE
    # ==========================================================

    bill_text = ""

    bill_text += "=" * 65 + "\n"
    bill_text += "                 PADMAKUMARI SUPERMARKET\n"
    bill_text += "=" * 65 + "\n"

    bill_text += f"Location : Wanaparthy\n"
    bill_text += f"Bill No  : {bill_number}\n"
    bill_text += f"Customer : {name}\n"
    bill_text += f"Date     : {date_time}\n"

    bill_text += "-" * 65 + "\n"

    bill_text += (
        f"{'S.No':<6}"
        f"{'Item':<15}"
        f"{'Qty':<10}"
        f"{'Price':<12}"
        f"{'Total':<12}\n"
    )

    bill_text += "-" * 65 + "\n"

    # Add products to text bill
    for index, product in enumerate(cart, start=1):

        bill_text += (
            f"{index:<6}"
            f"{product['item'].capitalize():<15}"
            f"{product['quantity']:<10}"
            f"Rs {product['price']:<9}"
            f"Rs {product['total']:<10}\n"
        )

    bill_text += "-" * 65 + "\n"

    bill_text += f"{'Subtotal':>45} : Rs {totalprice:.2f}\n"

    bill_text += (
        f"{'Discount (' + str(discount_rate) + '%)':>45}"
        f" : Rs {discount:.2f}\n"
    )

    bill_text += (
        f"{'Amount After Discount':>45}"
        f" : Rs {amount_after_discount:.2f}\n"
    )

    bill_text += (
        f"{'GST (' + str(gst_rate) + '%)':>45}"
        f" : Rs {gst:.2f}\n"
    )

    bill_text += "-" * 65 + "\n"

    bill_text += (
        f"{'FINAL AMOUNT':>45}"
        f" : Rs {finalamount:.2f}\n"
    )

    bill_text += "-" * 65 + "\n"

    bill_text += "              THANK YOU FOR SHOPPING!\n"

    bill_text += "=" * 65 + "\n"


    # ==========================================================
    # CREATE BILLS FOLDER
    # ==========================================================

    if not os.path.exists("Bills"):
        os.makedirs("Bills")


    # File name
    filename = f"Bills/{bill_number}.txt"


    # Save bill
    with open(filename, "w") as file:
        file.write(bill_text)


    print("\nBill generated successfully! ✅")
    print("Bill saved at:", filename)