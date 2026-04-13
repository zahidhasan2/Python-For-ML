import pytz,datetime,time
from datetime import datetime,UTC
dhaka=pytz.timezone("Asia/Dhaka")
utc=datetime.now(UTC)

print(utc.astimezone(dhaka))
print(utc)
print(pytz.all_timezones)
start=datetime.now()
time.sleep(5)
end=datetime.now()

print(end-start)