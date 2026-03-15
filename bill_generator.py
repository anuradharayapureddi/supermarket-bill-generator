
from datetime import datetime

print("--------------------- Welcome ----------------------")

name = input("Enter your name: ")

# List of items
lists = '''
Rice    Rs 20/kg
Sugar   Rs 30/kg
Salt    Rs 20/kg
Oil     Rs 110/liter
Paneer  Rs 150/kg
Maggi   Rs 80/kg
Boost   Rs 100/kg
Colgate Rs 85
Milk    Rs 40/liter
Curd    Rs 50/liter
Wheat   Rs 60/kg
'''

# variables
price = 0
pricelist = []
totalprice = 0
ilist = []
qlist = []
plist = []

# item prices
items = {
    'rice':20,'sugar':30,'salt':20,'oil':110,'paneer':150,
    'maggi':80,'boost':100,'colgate':85,'milk':40,'curd':50,'wheat':60
}

option = int(input("For list of items press 1: "))

if option == 1:
    print(lists)

for i in range(len(items)):

    choice = int(input("Press 1 to buy item or 2 to exit: "))

    if choice == 2:
        break

    if choice == 1:
        item = input("Enter item: ").lower()
        quantity = int(input("Enter quantity: "))

        if item in items:
            price = quantity * items[item]

            pricelist.append((item, quantity, price))

            totalprice += price

            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)

        else:
            print("Item not available")

    else:
        print("Wrong choice")

bill = input("Generate bill? (yes/no): ")

if bill == "yes":

    gst = (totalprice * 5) / 100
    finalamount = totalprice + gst

    print("\n")
    print(25*"=", "Padmakumari Supermarket", 25*"=")
    print(30*" ", "Wanaparthy")
    print("Name:", name, 15*" ", "Date:", datetime.now())
    print(70*"-")

    print(f"{'S.No':<5}{'Item':<12}{'Qty':<10}{'Price':<10}")

    for i in range(len(pricelist)):
        print(f"{i+1:<5}{ilist[i]:<12}{qlist[i]:<10}{plist[i]:<10}")

    print(70*"-")
    print(45*" ","Total Amount: Rs", totalprice)
    print(45*" ","GST (5%): Rs", gst)
    print(70*"-")
    print(45*" ","Final Amount: Rs", finalamount)
    print(70*"-")
    print(25*" ","Thanks for visiting")
    print(70*"-")
