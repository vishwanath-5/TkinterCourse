from tkinter import *
from PIL import ImageTk, Image
import requests
import json

root = Tk()
root.title("Weather")
# root.iconbitmap("/home/TkinterCourse/images")
root.geometry("400x40")
root.configure(background='green')

API_KEY = "656ebc063a50e216aa780890be74d08d"
url = (
    "https://api.openweathermap.org/data/2.5/air_pollution"
    f"?lat=26.8467&lon=80.9462&appid={API_KEY}"
)

try:
    api_request = requests.get(url)
    api = json.loads(api_request.content)
    city = 'Lucknow'
    pm25 = api['list'][0]['components']['pm2_5']
    if pm25 <= 30:
        quality = round((50 / 30) * pm25)
        category = "Good"
    elif pm25 <= 60:
        quality = round(50 + ((100 - 50) / (60 - 30)) * (pm25 - 30))
        category = "Satisfactory"
    elif pm25 <= 90:
        quality = round(100 + ((200 - 100) / (90 - 60)) * (pm25 - 60))
        category = "Moderate"
    elif pm25 <= 120:
        quality = round(200 + ((300 - 200) / (120 - 90)) * (pm25 - 90))
        category = "Poor"
    elif pm25 <= 250:
        quality = round(300 + ((400 - 300) / (250 - 120)) * (pm25 - 120))
        category = "Very Poor"
    else:
        quality = round(400 + ((500 - 400) / (500 - 250)) * (pm25 - 250))
        category = "Severe"

        
            
except Exception as e:
    api = "Error..."


myLabel = Label(root, text=city + " Air Quality "+str(quality)+" "+category, font=("Helvetica", 20), background="green")
myLabel.pack()

root.mainloop()