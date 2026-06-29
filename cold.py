def ali(var):
    if var == "pepsi":
        rate = 100
    elif var == "dew":
        rate=150
    elif var == "marinda":
        rate=200
    elif var == "slice":
        rate=250
    elif var == "sprite":
        rate=300
    else:
        print("invalid input")
        rate=0
    return rate

cart=[]
total=[]

print("Cold Store")
select=input("What do you Want to Drink? \n pepsi \n dew \n marinda \n slice \n sprite").lower()
price = ali(select)
if price > 0:
    print("\nDear Customer, your order is confirmed!")
    cart.append(select)
    total.append(price)
    for i in range(len(cart)):
        print(f"{i+1} - {cart[i].capitalize()} | Rs.{total[i]}")
    
    print(f"Your Total items are {len(cart)} and the total is Rs.{sum(total)}/")
else:
    print("Please choose a valid drink from the menu.")
    

    