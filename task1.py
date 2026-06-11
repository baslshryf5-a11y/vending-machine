# Vending Machine Program
products = {
    10: {"name": "Water", "price": 1.5},
    11: {"name": "Juice", "price": 3.5},
    12: {"name": "Biscuit", "price": 2.5},
    13: {"name": "Nut Mix", "price": 5}
}

print("Welcome to the Vending Machine")
print("------------------------------")

for key, value in products.items():
    print(f"{key}. {value['name']} - {value['price']} SAR")

choice = int(input("Select a product number: "))

if choice in products:
    money = float(input("Insert money (SAR): "))
    price = products[choice]["price"]

    if money >= price:
        change = money - price
        print(f"Please take your {products[choice]['name']}")
        print(f"Change: {change} SAR")
    else:
        print("Insufficient balance. Transaction cancelled.")
else:
    print("Invalid selection.")