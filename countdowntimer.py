import time
timer = int(input("what is your time limit:"))
for x in range (timer,0,-1):
    seconds = x % 60 
    minutes =x%3600 // 60
    hours =x//3600
    
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)#waiting time to print the next second
print("i am done")
