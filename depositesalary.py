def deposite_salary():
    income = int(input("enter the salary ₹:"))
    return income
def house_rent(balance):
    rent = int(input("enter the rent of you house ₹:"))
    if balance < rent:
        print("insufficient balance")
        return 0
    elif rent <0:
        print("enter the valid house rent")
        return 0
    else:
        return rent
def electric_charges(balance):
    charges = int(input("enter the amount of electric charges ₹: "))
    if balance < charges:
        print("insufficient balance")
        return 0
    elif balance <=0:
        print("enter the charges greater than zero")
        return 0
    else:
        return charges
        
    
    
balance = 0



balance+=deposite_salary()

balance-=house_rent(balance)
balance-=electric_charges(balance)
print(f"your remaining balance is:{balance}")

