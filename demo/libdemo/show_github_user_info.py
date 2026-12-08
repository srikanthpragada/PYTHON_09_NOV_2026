import requests

user = input("Enter Your GitHub Username: ")
response = requests.get(f"https://api.github.com/users/{user}")

if response.status_code != 200:
    print('Sorry! Could not get details!')
    exit()

details = response.json()     # Convert json to dict

print(f"Name      : {details['name']}")
print(f"Company   : {details['company']}")
print(f"Location  : {details['location']}")
print(f"Created ON: {details['created_at']}")
print(f"Followers : {details['followers']}")
print(f"Repos     : {details['public_repos']}")