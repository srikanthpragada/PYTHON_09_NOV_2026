import requests
from bs4 import BeautifulSoup


response = requests.get("https://www.tiobe.com/tiobe-index")
if response.status_code != 200:
    print("Sorry! Could not get details!")
    exit(1)

soup = BeautifulSoup(response.text, 'html.parser')

#print(len(response.text))

table = soup.find(id = 'top20')
if table is None:
    print("Sorry! Could not get top 20!")
    exit(2)


print(table)