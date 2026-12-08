# list student name and age in years in sorted order by age

from datetime import datetime

f = open("students.txt", "r")
students = {}
for line in f.readlines():
    parts = line.strip().split(",")
    if len(parts) < 2:
        continue

    try:
        dob = datetime.strptime(parts[1], "%d-%m-%Y")
    except:
        try:
            dob = datetime.strptime(parts[1], "%m-%d-%Y")
        except:
            continue

    years = (datetime.today() - dob).days // 365
    students[parts[0]] = years

f.close()

for name, age in sorted(students.items(), key = lambda t : t[1] ):
    print(f"{name:20}  {age:2}")