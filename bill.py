from datetime import datetime

print("-------------------------WELCOME--------------------------")
name = input("Enter Customer Name:")

lists = '''
T-shirts        Rs 350
Polo shirts     Rs 400
Casual shirts   Rs 450
Sweaters        Rs 580
Hoodies         Rs 550
Sweatshirts     Rs 500
Suits           Rs 680
Blazers         Rs 780
Jeans           Rs 800
Trousers        Rs 800
Cargo pants     Rs 850
Shorts          Rs 450
'''


price = 0
pricelist = []
totalprice = 0
ilist = []
qlist = []
plist = []

items = {
    'T-shirts': 350,
    'Polo shirts': 400,
    'Casual shirts': 450,
    'Sweaters': 580,
    'Hoodies': 550,
    'Sweatshirts': 500,
    'Suits': 680,
    'Blazers': 780,
    'Jeans': 800,
    'Trousers': 800,
    'Cargo pants': 850,
    'Shorts': 450
}

option = int(input("For list of items press 1:"))
if option == 1:
    print(lists)


while True:
    inp1 = int(input("If you want to buy press 1 or 2 for exit:"))
    if inp1 == 2:
        break
    if inp1 == 1:
        item = input("Enter your item:").strip()
        quantity = int(input("Enter quantity:"))
        if item in items.keys():
            price = quantity * (items[item])
            pricelist.append((item, quantity, items[item], price))
            totalprice += price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
        else:
            print(" Sorry, the item you entered is not available")
    else:
        print(" You entered wrong number")


if totalprice != 0:
    gst = (totalprice * 5) / 100
    finalamount = gst + totalprice

    print("=" * 25, "SYED MEN WEAR", "=" * 25) 
    print(" " * 28, "PALAMANER")
    print("Name:", name, " " * 20, "Date:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("-" * 75)
    print("S.No", 8 * " ", 'Item', 12 * " ", 'Quantity', 5 * " ", 'Price')
    for i in range(len(pricelist)):
        print(i + 1, 8 * ' ', ilist[i], 12 * ' ', qlist[i], 10 * " ", plist[i])
    print("-" * 75)
    print(" " * 50, 'Total Amount: Rs', totalprice)
    print("GST Amount", 40 * " ", 'Rs', gst)
    print("-" * 75)
    print(" " * 50, 'Final Amount: Rs', finalamount)
    print("-" * 75)
    print(" " * 20, " THANKS FOR VISITING ")
    print("-" * 75)

else:
    print("No items purchased. Billing cancelled.")
