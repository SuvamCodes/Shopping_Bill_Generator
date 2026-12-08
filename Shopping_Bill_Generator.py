DISCOUNT_LIMIT = 1000   # discount if subtotal >= Rs.1000
DISCOUNT_RATE = 10      # 10% discount
TAX_RATE = 5            # 5% tax

# 1. Product list
products = {
    1: ("Rice (1kg)", 60),
    2: ("Sugar (1kg)", 45),
    3: ("Milk (1L)", 30),
    4: ("Biscuits", 20),
    5: ("Soap", 35),
}

# 2. Display products
print("======= PRODUCT LIST =======")
print("No  Product        Price")
for no, (name, price) in products.items():
    print(f"{no:<3} {name:<14} Rs.{price:.2f}")

# 3. Select product and quantity (with validation)
cart = {}
while True:
    choice = input("\nEnter product number (0 to finish): ")
    if choice == "0":
        break
    if not choice.isdigit() or int(choice) not in products:
        print("Invalid product!")
        continue
    qty = input("Enter quantity: ")
    if not qty.isdigit() or int(qty) <= 0:
        print("Invalid quantity!")
        continue
    cart[int(choice)] = cart.get(int(choice), 0) + int(qty)

if not cart:
    print("\nNo items purchased.")
    raise SystemExit
