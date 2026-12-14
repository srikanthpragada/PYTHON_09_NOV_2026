import re

try:
    f =  open("products.txt", "rt")
except:
    print("Sorry could not open the file!")
    exit()


products = {}
for line in f.readlines():
    line = line.strip()
    if len(line) == 0:
        continue    # Ignore blank line

    # look for name
    name = re.search('[A-Za-z ]+', line)
    if name is None:
        continue     # name not found



    product_name = name.group().strip()


    # look for price
    price = re.search(r'\d+', line)
    if price is None:
        continue     # price not found

    product_price = int(price.group())
    products[product_name] = product_price



for name, price in sorted(products.items()):
    print(f"{name:20}  {price:8}")


f.close()