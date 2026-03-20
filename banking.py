def show_balance():
    print("-----------------------------------------")
    print(f"your available balance is ₹{balance:.2f}")
    print("-----------------------------------------")
def deposite():
    
    amount = int(input("enter the amount you wanna deposite:"))
    if amount <0:
        print("enter the valid amount")
        return 0
    else:
        return amount
def withdraw():
    amount = int(input("enter the amount you wanna withdraw:"))
    if amount <=0:
        print("amount should be greater than zero")
        return 0
    elif amount>balance:
        print("insufficient balance!")
        return 0
    else:
        return amount
balance =0
is_running=True
while is_running:
    print("1:enter to show balance")
    print("2:enter for deposite")
    print("3:enter for withdraw") 
    print("4:for exit")
    print("-------------------------------")
    choice = int(input("enter your valid choice:"))
    if choice == 1:
       
        show_balance()
        
    elif choice ==2:
        balance +=deposite()
    elif choice == 3:
        balance -=withdraw()
    elif choice ==4:
        is_running = False
        print("have a nice day!😊")
    else:
        print("enter the correct valid number")