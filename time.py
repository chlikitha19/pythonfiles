import time
timer = int(input("enter the time you wanna sleep for :"))
for sec in range(timer,0,-1):
    seconds= sec%60
    minutes= sec%3600//60
    hours= sec//3600
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)
    
    
    

print("heyy getup!!")

