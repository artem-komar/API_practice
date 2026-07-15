import requests
import pandas as pd
import matplotlib.pyplot as plt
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

raw_data=response.json()
# for i in range(5):
#     print(data_weather["hourly"]["time"][i], data_weather["hourly"]["temperature_2m"][i])
data_weather=pd.DataFrame(raw_data["hourly"])
# temp_more_20= data_weather[data_weather["temperature_2m"]>20]
# temp_more_20.to_csv("temp_more_20.csv", index=False)
# # print(temp_more_20)
# print(data_weather.describe())
fig, aboba=plt.subplots()
aboba.plot(data_weather["time"],data_weather["temperature_2m"],
           color="blue",marker="o")
aboba.set_title("Показники температури")
aboba.set_xlabel("Час")
aboba.set_ylabel("Температура")
plt.show()