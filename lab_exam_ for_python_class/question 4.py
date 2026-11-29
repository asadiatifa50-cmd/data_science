products = {
    "rice": 75,
    "milk": 90,
    "bread": 55,
    "egg": 15,
    "apple": 180,
    "oil": 190,
    "sugar": 130,
    "salt": 45,
    "soap": 60,
    "tea": 220
} 
print("Avalibale Product: ")
for item, price in products.items():
    print(item, ":", price)

orders={}

while True:
    choice= input ("Enter item name or done: ").lower() 

    if choice== "done":
        break
    if choice not in products:
        print("NOt avilable!")
        continue

    quantity= int(input("Enter the Quantity:"))
    if quantity<=0:
        print("Invalid Quantity")
        continue

    if choice in orders:
        orders[choice]+=quantity
    else:
        orders[choice]=quantity

#bill
print("ITEM BILL: ")

total=0
for choice, quantity in orders.items():
    unit_price=products[choice]
    item_total= unit_price*quantity
    total=+item_total

    print(
        choice,
        "price", unit_price,
        "Quantity", quantity,
        "Item total", item_total,
    )

print("total:", total)
