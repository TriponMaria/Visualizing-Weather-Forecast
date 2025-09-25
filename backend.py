import os
import requests

API_KEY_WEATHER = os.getenv("API_KEY_Weather")
place = "Barcelona"
url =  f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY_WEATHER}"
request = requests.get(url)
data = request.json()
for d in data["list"]:
    print(d['dt_txt'])
