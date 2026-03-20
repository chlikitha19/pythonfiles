#match case statements(switch):an alternative to using many 'elif' statements 
#                              execute some code fo a value matches a 'case'
#                              benefitis: cleaner and syntax is mroe readable
def day_of_week(day):
    if day ==1 :
        return "its sunday"
    elif day ==2 :
        return "its monday"
    elif day ==3:
        return "its tuesday"
    elif day ==4:
        return "its wednesday"
    elif day == 5:
        return "its thursday"
    elif day == 6:
        return "its friday"
    elif day ==7:
        return "its saturday"
    else:
        return "not a valid day"
print(day_of_week(1))
#instead of doing all if elif statements we can simply write in match case 
#match is the keyword and case will be the value we are gonna find
def day_of_week(day):
    match day:
        case 1 :
            return "its sunday"
        case 2:
            return "its monday"
        case 3:
            return "its tuesday"
        case 4:
            return "its wednesday"
        case 5:
            return "its thursday"
        case 6:
            return "its friday"
        case 7:
            return "its saturday"
        case _:                                     # you should place case _ for the else statement
            return "it is not a valid day"
print(day_of_week(4))