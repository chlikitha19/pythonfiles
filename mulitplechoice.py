questions = ("1.how weeks in a month?",
             "2.how many bones in human body?",
             "3.what is the largest state in india?",
             "4.what is biggest egg laying bird?")
options = (("a.3","b.4","c.5","d.6"),
           ("a.206","b.205","c.208","d.209"),
           ("a.telangana","b.andhra","c.goa","d.uttarpradesh"),
           ("a.sparrow","b.pigeon","c.ostrich","d.peocock"))
answers = ("b","a","d","c")
marks = 0
guess=[]
questions_pad=0
for question in questions:
    print(question)
    for option in options[questions_pad]:
        print(option)
    your_answer= input("enter your answer:")
    guess.append(your_answer)
    if your_answer== answers[questions_pad]:
        print("correct")
        marks+=1
    else:
        print("incorrect")
        print(f"the correct answer is {answers[questions_pad]}")
    questions_pad+=1
print(marks)
print(f"your final score is {marks}")
print(guess)
