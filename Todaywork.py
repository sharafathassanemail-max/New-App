# function in python
# is a modular programming in python
# user defined modules in python
# built in modules in python
# import math
# print(math.sqrt(16))
# from math import sqrt
# print(sqrt(16))
# from math import sqrt as s
# print(s(16))  
# import math as m
# print(m.sqrt(16))
# def function_name(parameters):
#     # function body
#     return value
def sharafat():
    select=int(input("what do you want to use? \n1. atmachine \n2. curency \n3. nothing "))
    if select==1:
        balance=10000
        print(f"Your balance is {balance}")
        withdraw=int(input("Enter amount to withdraw:"))
        if withdraw<=balance:
            balance=balance-withdraw
            print(f"Your new balance is {balance}")
        else:
            print("Insufficient funds")
    elif select==2:
        def usd(pkr):
            pk=pkr*280
            return pk
        def euro(pkr):
            pk=pkr*330
            return pk
        def riyal(pkr):
            pk=pkr*74
            return pk
        def ringit(pkr):
            pk=pkr*71
            return pk
        def pound(pkr):
            pk=pkr*378
            return pk
        def darham(pkr):
            pk=pkr*76
            return pk

        print("="*50,"Curency Exchange","="*50)

        while True:
            
            cur=eval(input("Enter the Ammount of Currency You Have:"))
            select=input("Which Currency Do You Want To Exchange With Pakistani Rupee:\n1. USD \n2. EURO \n3. RIYAL \n4. RINGIT \n5. POUND \n6. DARHAM \n-->")

            if select=="1":
                print(f"Here is your Converted Ammount in $ USD:{usd(cur)}")
            elif select=="2":
                print(f"Here is your Currency Amount in $ EURO:{euro(cur)}")
            elif select=="3":
                print(f"Here is your Currency Ammount n $ RIYAL:{riyal(cur)}")
            elif select=="4":
                print(f"Here is your Currency Ammount in $ RINGIT:{ringit(cur)}")
            elif select=="5":
                print(f"Here is your Currency Ammount in $ POUND:{pound(cur)}")
            elif select=="6":
                print(f"Here is your Currency Ammount in $ DARHAM:{darham(cur)}")
            else:
                print("Wronge Input")

            rerun=input("Do You want to Again Convert? (yes/no)").lower()
            if rerun=="yes":
                continue
            else:
                print("Thank You")
            break

