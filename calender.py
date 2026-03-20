import calendar
import datetime
print(calendar.TextCalendar(firstweekday=6).formatmonth(2025,9))
n=(calendar.weekday(2025,9,15))
print(calendar.day_name[n])


#If firstweekday=0, weeks start on Monday.

#If firstweekday=6, weeks start on Sunday.
#print(calendar.TextCalendar(firstweekday=6).formatyear(2025,9))
print(f"todays date is : {datetime.date.today()}")
exacttime =print(datetime.datetime.now().strftime("%d-%m-%y %H:%M:%S"))
duetime = print(f"todays duetime is : {datetime.time(12,30,00)}")

