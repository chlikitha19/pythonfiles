import datetime
target_time = datetime.datetime(2025,9,21,21,21,00)
current_time = datetime.datetime.now()
if current_time < target_time:
    print("your due time is not completed yet!!")
    print(f"you still have {target_time - current_time}")
elif current_time == target_time:
    print("your due time is today...")
else:
    print("your due time is already done")