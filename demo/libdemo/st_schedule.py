import requests
from bs4 import BeautifulSoup

url = "https://www.srikanthtechnologies.com/default.aspx"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    # "Accept": (
    #     "text/html,application/xhtml+xml,"
    # ),
    # "Accept-Language": "en-US,en;q=0.9",
    # "Connection": "keep-alive"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=30
    )
except requests.exceptions.RequestException as e:
    print("Request failed:", e)
    exit(1)

if response.status_code != 200:
    print("Sorry! Could not get details from website!")
    exit(2)

soup = BeautifulSoup(response.text, "html.parser")

table = soup.find(id="GridView2")

rows = table.find_all("tr")

for row in rows[1:]:
   cols = row.find_all("td")
   subject = cols[1].text
   timings = cols[2].text
   stdate = cols[3].text

   print(f"{subject:40}  {timings:20} {stdate:10}")