import random
list = ["rock","paper","scissors"]
your_score =0
computer_score =0
number=int(input("enter the number of games you wanna play :"))
for i in range(0,number):
   
   your_choice = input("what is your choice:")
   
   if your_choice not in list:
      print("enter the valid choice")
      your_choice = input("what is your choice:")
      
   else:
      
      print(f"your choice is :{your_choice}")
      
   computer_choice = random.choice(list)
   print(f"computer choice is :{computer_choice}")
   if your_choice ==computer_choice:
      print("its tie")
   elif((your_choice == "rock" and computer_choice == "scissors")or
       ( your_choice == "paper" and computer_choice == "scissors")or
       (your_choice == "paper" and computer_choice =="rock")):
      print("computer won")
      
      computer_score+=1
      
   else:
      print("you won")
      
      your_score+=1
print("total scores are:")
print(f"computer score is {computer_score}")
print(f"your score is {your_score}")
if your_score > computer_score:
   print("you won!!!😁😁")
else:
   print("computer won!!😒😒")
      