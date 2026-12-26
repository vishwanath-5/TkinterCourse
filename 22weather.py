import os
from tkinter import *
from PIL import ImageTk, Image
import requests
import json
from dotenv import load_dotenv

load_dotenv()

root = Tk()
root.title("AIR QUALITY")
# root.iconbitmap("/home/TkinterCourse/images")
root.geometry("400x40")

API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError("API_KEY not found. Add it to your .env file.")

url = (
    "https://api.openweathermap.org/data/2.5/air_pollution"
    f"?lat=26.8467&lon=80.9462&appid={API_KEY}"
)
# url = (
#     "https://api.openweathermap.org/data/2.5/air_pollution"
#     f"?lat=17.3850&lon=78.4867&appid={API_KEY}"
# )

try:
    api_request = requests.get(url)
    api = json.loads(api_request.content)
    # For city
    lat = api['coord']['lat']
    lon = api['coord']['lon']
    # Get city name from coordinates
    geo_url = (
        "http://api.openweathermap.org/geo/1.0/reverse"
        f"?lat={lat}&lon={lon}&limit=1&appid={API_KEY}"
    )
    geo_response = requests.get(geo_url)
    geo_data = geo_response.json()
    city = geo_data[0]["name"]

    pm25 = api['list'][0]['components']['pm2_5']
    if pm25 <= 30:
        quality = round((50 / 30) * pm25)
        category = "Good"
    elif pm25 <= 60:
        quality = round(50 + ((100 - 50) / (60 - 30)) * (pm25 - 30))
        category = "Moderate"
    elif pm25 <= 90:
        quality = round(100 + ((200 - 100) / (90 - 60)) * (pm25 - 60))
        category = "Unhealthy for Sensitive Groups"
    elif pm25 <= 120:
        quality = round(200 + ((300 - 200) / (120 - 90)) * (pm25 - 90))
        category = "Unhealthy"
    elif pm25 <= 250:
        quality = round(300 + ((400 - 300) / (250 - 120)) * (pm25 - 120))
        category = "Very Unhealthy"
    else:
        quality = round(400 + ((500 - 400) / (500 - 250)) * (pm25 - 250))
        category = "Hazardous"

    if category=='Good':
        weather_color = "#00CC00"
    elif category == "Moderate":
        weather_color = "#FFFF00"
    elif category=='Unhealty for Sensitive Groups':
        weather_color = "#FF9900"
    elif category=='Unhealthy':
        weather_color = "#FF0000"
    elif category=='Very Unhealthy':
        weather_color = "#990066"
    elif category=='Hazardous':
        weather_color = "#660000"
        
    root.configure(background=weather_color)

    myLabel = Label(root, text=city + " Air Quality "+str(quality)+" "+category, font=("Helvetica", 20), background=weather_color)
    myLabel.pack()
             
except Exception as e:
    api = "Error..."
    myLabel = Label(root, text="Error in fetching AQI", font=("Helvetica", 20))
    myLabel.pack()




root.mainloop()