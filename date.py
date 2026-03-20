import datetime
date = datetime.date(2025,1,15)
todaydate = datetime.date.today()
timetoday = datetime.time(12,30,0)
timenow = datetime.datetime.now()
timenow = timenow.strftime("%H:%M:%S %d-%m-%Y")

target_datetime=datetime.datetime(2026,5,13,12,30,5)
current_datetime = datetime.datetime.now()
print(f"targetdatetime  is {target_datetime}")
print(f"current_datetime is {current_datetime}")
if target_datetime>current_datetime:
    print("target date is no completed yet!!!")
else:
    print("target date is completed")