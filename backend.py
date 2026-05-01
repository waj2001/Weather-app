import requests

import json

url ="https://api.weatherapi.com/v1/current.json?key=257f82792084463c995180243250302&q="+input("Dear user Enter your city :-")
df =requests.get(url)
data = json.loads(df.content)
print("Temprature in celcius= ", data["current"]["temp_c"])
print("Temprature in Fernhite= ", data["current"]["temp_f"])
print("Temprature in humidity= ", data["current"]["humidity"])