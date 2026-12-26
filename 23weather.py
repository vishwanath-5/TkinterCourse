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
root.geometry("600x100")

API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise ValueError("API_KEY not found. Add it to your .env file.")

# Create Zipcode Lookup function
def zipLookup():
    zipcode = zip_entry.get()
    try:
        # Get latitude and longitude from ZIP code
        geo_url = (
            "http://api.openweathermap.org/geo/1.0/zip"
            f"?zip={zipcode},IN&appid={API_KEY}"
        )
        geo_response = requests.get(geo_url)
        geo_data = geo_response.json()
        lat = geo_data["lat"]
        lon = geo_data["lon"]
        city = geo_data["name"]

        # Get Air Quality
        url = (
            "https://api.openweathermap.org/data/2.5/air_pollution"
            f"?lat={lat}&lon={lon}&appid={API_KEY}"
        )
        api_request = requests.get(url)
        api = json.loads(api_request.content)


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
        elif category=='Unhealthy for Sensitive Groups':
            weather_color = "#FF9900"
        elif category=='Unhealthy':
            weather_color = "#FF0000"
        elif category=='Very Unhealthy':
            weather_color = "#990066"
        elif category=='Hazardous':
            weather_color = "#660000"
            
        root.configure(background=weather_color)

        myLabel = Label(root, text=city + " Air Quality "+str(quality)+" "+category, font=("Helvetica", 20), background=weather_color)
        myLabel.grid(row=1, column=0, columnspan=3)
                
    except Exception as e:
        print("ERROR:", e)
        myLabel = Label(root, text="Error in fetching AQI", font=("Helvetica", 20))
        myLabel.grid(row=1, column=0, columnspan=3)

zip_entry = Entry(root)
zip_entry.grid(row=0, column=1, padx=10, pady=10)

zipButton = Button(root, text="Lookup Zipcode", command=zipLookup)
zipButton.grid(row=0, column=2, padx=10, pady=10)

myLabel = Label(root, text="Enter ZIP/PIN code",font=("Helvetica", 10))
myLabel.grid(row=0, column=0, padx=10, pady=10)

root.mainloop()