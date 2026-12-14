import requests
from bs4 import BeautifulSoup

WEBSITE = "https://www.srikanthtechnologies.com"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(WEBSITE, headers=headers)

if response.status_code != 200:
    print("Sorry! could not get details")
    exit(1)

soup = BeautifulSoup(response.text, 'html.parser')

links = soup.find_all('a')

urls = set()
for link in links:
    url = link.get("href", "").strip()

    if url == "#" or url.startswith("javascript:void") or url == "":
        continue



    if not url.startswith("http"):    # Not an absolute URL
        url = WEBSITE + (url if url.startswith("/") else "/" + url)

    urls.add(url)

for url in sorted(urls):
    print(url)
