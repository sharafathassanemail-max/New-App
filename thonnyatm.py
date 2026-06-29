# i = 1
# while i <= 100:
#     print("thank you")
#     i+=1




def atm():
    

    control=True
    while control:
        card=int(input("Insert your Card: \n1. Card inserted \n2. card error"))
        if card==1:
            chance=3
            while chance>=0:
                pin=int(input("Enter Your Pin to proceed:"))
                if pin==1234:
                    print("Welcome to the ATM")
                    balence=50000
                    select=input("Select any option \n1. Fast cash \n2. Cash withdrawl \n3. balence inquiry \n Type anything for exit")
                    if select=="1":
                        print("Proceeding to Fast Cash")
                    elif select=="2":
                        print("Proceeding to Cash Withdrawl")
                    elif select=="3":
                        print("Proceeding to Balence Inquiry")
                    else:
                        print("Exiting")
                    control=False
                    break
                else:
                    print(f"you have {chance} chances left! ")
                    chance=chance-1
                    continue
            else:
                print("Card has been captured!")
                break
                  #break          
        else:
            print("Card Error")
            rerun=int(input("Do you want to insert card again? \n1. yes \n2. NO:"))
            if rerun==1:
                continue
            else:
                print("Thank you for visiting us!")
                break
