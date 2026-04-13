
from datetime import datetime,timedelta

today=datetime.today().date()

tomorrow=today+timedelta(days=1)
yesterday=today-timedelta(days=1)

now=datetime.today()
new_time=now+timedelta(hours=5,minutes=30)
print(today,tomorrow,yesterday)
print(now,new_time)

date1=datetime(2025,12,25)
date2=datetime(2025,12,5)
print(date1-date2)