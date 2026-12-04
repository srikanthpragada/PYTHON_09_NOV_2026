import json

with open("customers.json", "rt") as f:
    customers = json.load(f)

# print(customers)

total_age = 0
for customer in customers:
    total_age += customer['age']

print(total_age / len(customers))
