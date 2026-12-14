import requests

city = input("Enter the city name:")
geo_response = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}")

if geo_response.status_code != 200:
    print('sorry could not get geo coding!')
    exit(1)   # error while getting geocoding

geo_coding = geo_response.json()  # convert json to dict - This is called deserialization

city_info = geo_coding["results"][0]
lat = city_info['latitude']
lon = city_info['longitude']

print(f"latitude : {city_info['latitude']}")
print(f"longitude : {city_info['longitude']}")

weather_response = requests.get(
    f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true")

if weather_response.status_code != 200:
    print('sorry could not get weather details!')
    exit(2)    # Error while getting weather

weather = weather_response.json()

current_weather = weather['current_weather']

print(f"Temperature : {current_weather['temperature']}")
print(f"Wind Speed  : {current_weather['windspeed']}")
print(f"Is it day   : {'Yes' if current_weather['is_day'] == 1 else 'No'}")
