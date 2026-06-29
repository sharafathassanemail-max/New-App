# def helo():
#     print("hello,world!")
# 
# helo()

#Function in python
#is modular programing in python
#user define modules in python

def rafay():
    select=input("What you Want to Use? \n1. calc \n2. marksheet \n3. nothing")
    if select=="calc":
        num1=int(input("Enter a number 1:"))
        num2=int(input("Enter a number 2:"))
        print(f"This is Addition:{num1+num2} \nThis is Subtraction:{num1-num2} \nThis is Multiplication:{num1*num2} \nThis is Division:{num1/num2}")
    elif select=="marksheet":
        obtain=int(input("Enter your obtain marks:"))
        total=500
        per=(obtain/total)*100
        if per>=70:
            grade="A+"
        else:
            grade="fail"
            print(grade)
