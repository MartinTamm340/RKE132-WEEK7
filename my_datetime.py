import datetime

now = datetime.datetime.now()

print(now.year) #Kuvab praeguse aasta (2025)
print(now.month)#Kuvab praeguse kuu (1-12)
print(now.day)#Kuvab kuupäeva numbri (1-31)
print(now.hour)#Kuvab tunni (0-23)


weekday = now.strftime("%A")
print(weekday)