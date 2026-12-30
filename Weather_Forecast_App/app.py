import tkinter as tk
from tkinter import messagebox
import requests

# Open-Meteo is free and does not require an API key.
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

def get_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning("Missing city", "Please enter a city name.")
        return

    result_label.config(text="Loading weather...")
    root.update_idletasks()

    try:
        # Find the city's latitude and longitude.
        place_response = requests.get(
            GEOCODING_URL,
            params={"name": city, "count": 1, "language": "en", "format": "json"},
            timeout=10
        )
        place_response.raise_for_status()
        places = place_response.json().get("results")

        if not places:
            result_label.config(text="City not found. Try another name.")
            return

        place = places[0]
        latitude = place["latitude"]
        longitude = place["longitude"]
        city_name = place["name"]
        country = place.get("country", "")

        # Get current weather for the selected location.
        weather_response = requests.get(
            WEATHER_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m,weather_code",
                "timezone": "auto"
            },
            timeout=10
        )
        weather_response.raise_for_status()
        current = weather_response.json()["current"]

        weather_codes = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Fog",
            48: "Depositing rime fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Slight snow",
            73: "Moderate snow",
            75: "Heavy snow",
            80: "Rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            95: "Thunderstorm"
        }

        description = weather_codes.get(current["weather_code"], "Weather information")
        output = (
            f"{city_name}, {country}\n"
            f"------------------------------\n"
            f"Weather: {description}\n"
            f"Temperature: {current['temperature_2m']} °C\n"
            f"Feels like: {current['apparent_temperature']} °C\n"
            f"Humidity: {current['relative_humidity_2m']}%\n"
            f"Wind speed: {current['wind_speed_10m']} km/h\n"
            f"Updated: {current['time']}"
        )
        result_label.config(text=output)

    except requests.exceptions.RequestException:
        result_label.config(text="Could not connect. Check your internet and try again.")
    except (KeyError, ValueError):
        result_label.config(text="Weather data is unavailable. Please try again.")

# Main application window
root = tk.Tk()
root.title("Weather Forecast App")
root.geometry("430x480")
root.resizable(False, False)
root.configure(bg="#211b3a")

title_label = tk.Label(
    root, text="WEATHER FORECAST",
    font=("Arial", 20, "bold"),
    fg="white", bg="#211b3a"
)
title_label.pack(pady=(28, 8))

subtitle = tk.Label(
    root, text="Check the current weather in any city",
    font=("Arial", 10), fg="#d8d2ef", bg="#211b3a"
)
subtitle.pack(pady=(0, 20))

city_entry = tk.Entry(
    root, font=("Arial", 13), justify="center",
    width=25, relief="flat"
)
city_entry.pack(ipady=9, pady=5)
city_entry.insert(0, "Enter city name")

search_button = tk.Button(
    root, text="Get Weather", command=get_weather,
    font=("Arial", 12, "bold"),
    bg="#9b7bdb", fg="white",
    activebackground="#8060c0",
    relief="flat", cursor="hand2"
)
search_button.pack(pady=16, ipadx=18, ipady=7)

result_label = tk.Label(
    root, text="Your weather details will appear here.",
    font=("Arial", 11), fg="white", bg="#30284f",
    justify="center", wraplength=360,
    padx=18, pady=22
)
result_label.pack(padx=25, fill="both", expand=True, pady=(5, 20))

footer = tk.Label(
    root, text="Data provided by Open-Meteo",
    font=("Arial", 8), fg="#c9c1df", bg="#211b3a"
)
footer.pack(pady=(0, 10))

root.mainloop()
