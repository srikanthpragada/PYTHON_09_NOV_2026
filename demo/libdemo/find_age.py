from datetime import datetime

dobstr = input("Enter dob [yyyymmdd]: ")
dob = datetime.strptime(dobstr, "%Y%m%d")
diff = datetime.today() - dob

years = diff.days // 365
months = diff.days % 365 // 30
days = diff.days - (years * 365 + months * 30)

print(f"{years}  years, {months} months, {days} days")