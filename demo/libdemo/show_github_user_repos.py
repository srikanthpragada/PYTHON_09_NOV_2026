import requests
from datetime import datetime

def getdate(repo : dict) -> datetime:
    created_at = datetime.strptime(repo['created_at'][:10],"%Y-%m-%d")
    return created_at


user = input("Enter Your GitHub Username: ")
response = requests.get(f"https://api.github.com/users/{user}/repos")

if response.status_code != 200:
    print('Sorry! Could not get details!')
    exit()

repos = response.json()     # Convert json to dict

for repo in sorted(repos, key = getdate, reverse = True):
    print(repo['name'])
    print(repo['description'])
    print(repo['created_at'])
    print('-' * 50)