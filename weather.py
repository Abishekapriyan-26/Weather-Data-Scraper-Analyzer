import requests
import pandas as pd
import matplotlib.pyplot as plt
r=requests.get("https://api.open-meteo.com/v1/forecast",params={"latitude":13.08,"longitude":80.27,"past_days":7,"forecast_days":1,"daily":"temperature_2m_max,temperature_2m_min,precipitation_sum","timezone":"Asia/Kolkata"},timeout=30)
r.raise_for_status()
d=pd.DataFrame(r.json()["daily"])
d.to_csv("weather.csv",index=False)
print(d.describe())
d.plot(x="time",y=["temperature_2m_max","temperature_2m_min"])
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("weather.png")
