from datetime import datetime, date, time

today = date.today()
print(today)

current_time = datetime.now()
print(current_time)

# hour must be between 0 and 23
a = time(hour=23, minute=44, second=55)
print(a.hour)
print(a.minute)
print(a.second)
print(current_time.strftime("%a %d - %b - %Y %H:%M:%S"))
