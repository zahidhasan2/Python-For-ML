import datetime

now = datetime.datetime.now()
# today_date=datetime.date.today()
# today_time=datetime.datetime.now().time
# print(now)
# print(today_date)


# x = datetime.datetime(2020, 5, 17)
# print(x)

formated_date=now.strftime("%d/%m/%Y,%H:%M:%S")
print(formated_date)

date_str="25-12-2030 10:45:00"
parsed_date=datetime.datetime.strptime(date_str,"%d-%m-%Y %H:%M:%S")
print(parsed_date)