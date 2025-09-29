import os
import requests
from datetime import datetime

API_KEY_WEATHER = os.getenv("API_KEY_Weather")
place = "Barcelona"

def get_data(place, nr_of_days):
    url =  f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY_WEATHER}"
    request = requests.get(url)
    data = request.json()
    dt_list = sorted(set([datetime.strptime(d['dt_txt'], "%Y-%m-%d %H:%M:%S").date() for  d in data["list"]]))
    dt_list = dt_list[:nr_of_days]
    filtered_data = []

    for dt in dt_list:
        for d in data["list"]:
            date = datetime.strptime(d['dt_txt'], "%Y-%m-%d %H:%M:%S").date()
            if date == dt:
                filtered_data.append(d)

    return filtered_data


if __name__ == "__main__":
    result = get_data("Barcelona", 5)
    for r in result:
        print(r["weather"][0]['main'].lower())
