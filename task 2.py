import requests

URL="https://api.open-meteo.com/v1/forecast"
params ={"latitude":50.90806,
         "longitude":34.80333,
         "hourly":"temperature_2m,wind_speed_10m",
}

response=requests.get(url=URL,params=params)
if response.status_code == 200:
    print("Get data")
else:
    print(f"Дані не отримано {response.status_code}")

data_weather=response.json()
print(data_weather)
for i in range(5):
    print(data_weather["hourly"]["time"][i], data_weather["hourly"]["temperature_2m"][i])

