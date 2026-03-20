#exception = an event that interrupts the flow of progrma 
# (zerodivisionError ,TypeError , valueError)
#1.try, 2.except, 3.finally


#try Block
#The code that might cause an error goes inside try.

#If there’s no error, except is skipped.


#2️⃣ except Block
#Runs only if an error occurs in try.

#Can handle specific errors (e.g., ZeroDivisionError).

#3️⃣ finally Block
#Runs no matter what (whether there’s an error or not).

#Often used to release resources (e.g., close files, disconnect from database).


try:
    
    number = int(input("enter the number:"))
    print(f"{1/number:.2f}")
except ZeroDivisionError:
    print("you can't divide by zero idiot:")
except ValueError:
    print("error occurs when you not written a number")
except Exception:
    print("something went wrong")
finally:
    print("your are done now !!!")
