import tkinter as tk
from tkinter import messagebox
import requests

# --- Constants ---
API_KEY = "your_openweathermap_api_key_here"  # Replace this with your real key
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

# --- Function to get weather ---
def get_weather():
    city = city_entry.get()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if data["cod"] != 200:
            messagebox.showerror("Error", f"City not found: {city}")
            return

        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]

        result = f"🌡️ Temp: {temp}°C\n🌥️ Description: {desc.title()}\n💧 Humidity: {humidity}%\n💨 Wind: {wind} m/s"
        output_label.config(text=result)

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong:\n{e}")

# --- GUI Setup ---
root = tk.Tk()
root.title("🌤️ Weather App")
root.geometry("400x300")
root.configure(bg="#e0f7fa")

title = tk.Label(root, text="Weather Forecast", font=("Arial", 18, "bold"), bg="#e0f7fa")
title.pack(pady=10)

city_entry = tk.Entry(root, font=("Arial", 14), width=30)
city_entry.pack(pady=10)

get_button = tk.Button(root, text="Get Weather", font=("Arial", 12), command=get_weather)
get_button.pack(pady=5)

output_label = tk.Label(root, text="", font=("Arial", 12), bg="#e0f7fa", justify="left")
output_label.pack(pady=10)

root.mainloop()
