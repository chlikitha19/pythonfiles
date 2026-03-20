import random
dice_art ={
    1: ("--------",
        "|       |",
        "|   .   |",
        "|       |",
        "--------"),
    2: ("--------",
        "| .      |",
        "|        |",
        "|     .  |",
        "--------"),
    3: ("--------",
        "| .      |",
        "|   .    |",
        "|     .  |",
        "--------"),
    4: ("--------",
        "| .    . |",
        "|        |",
        "| .    . |",
        "--------"),
    5: ("--------",
        "| .   .  |",
        "|   .    |",
        "| .   .  |",
        "--------"),
    6: ("--------",
        "| .   .  |",
        "| .   .  |",
        "| .   .  |",
        "--------"),
        }
total = 0
list=[]
num_of_dice = int(input("how many times do you wanna roll the dice:"))
for x in range (num_of_dice):
    number = random.randint(1,6)
    list.append(number)
for x in list:                          #     Go through each roll in the rolls list. #For each roll, get the corresponding ASCII art from dice_art and print it line by line
    for line in dice_art.get(x):
        print(line)
total = sum(list)
print(total)   