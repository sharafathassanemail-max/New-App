def ali(var):
    # Fixed indentation: everything inside the function must be indented
    if var == "pepsi":
        rate = 100
    elif var == "dew":
        rate = 150
    elif var == "marinda":
        rate = 200
    elif var == "slice":
        rate = 250
    elif var == "sprite": # Added the missing '==' operator
        rate = 300
    else:
        print("Invalid input")
        rate = 0
    return rate

cart = []
total = []

print("--- Cold Store ---")
# Added .lower() so "Pepsi" or "PEPSI" also works
select = input("What do you want to drink? \npepsi \ndew \nmarinda \nslice \nsprite\nInput: ").lower()

# Step 1: Call the function to get the price
price = ali(select)

# Step 2: Logic to add to cart if the price is valid
if price > 0:
    print("\nDear Customer, your order is confirmed!")
    cart.append(select)
    total.append(price)

    # Step 3: Print the receipt (moved outside the sprite-only block)
    print("-" * 20)
    for i in range(len(cart)):
        print(f"{i+1} - {cart[i].capitalize()} | Rs.{total[i]}")
    
    print(f"Your Total items are {len(cart)} and the total is Rs.{sum(total)}/")
else:
    print("Please choose a valid drink from the menu.")