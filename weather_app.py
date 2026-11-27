
import os
import time
import requests
import tkinter as tk
from tkinter import messagebox
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

API_URL = "https://api.openweathermap.org/data/2.5/forecast"

# Cache: city -> (timestamp, weather data)
cache = {}
CACHE_DURATION = 600  # 10 minutes


def get_weather(city):
    city = city.strip()

    if not city:
        raise ValueError("Please enter a city name.")

    # Check cache first
    key = city.lower()
    if key in cache:
        timestamp, data = cache[key]
        if time.time() - timestamp < CACHE_DURATION:
            return data

    if not API_KEY:
        raise RuntimeError(
            "API key missing. Please configure your .env file."
        )

    try:
        response = requests.get(
            API_URL,
            params={
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            },
            timeout=10
        )

        if response.status_code == 401:
            raise RuntimeError(
                "Invalid or inactive API key. Check your key and try again."
            )

        if response.status_code == 404:
            raise ValueError(
                "City not found. Please check the city name."
            )

        if response.status_code == 429:
            raise RuntimeError(
                "API request limit reached. Please try later."
            )

        response.raise_for_status()

        # Parse JSON response
        data = response.json()

        forecast = data["list"][0]
        weather_info = forecast["weather"][0]

        result = {
            "city": data["city"]["name"],
            "temperature": forecast["main"]["temp"],
            "humidity": forecast["main"]["humidity"],
            "description": weather_info["description"].capitalize(),
            "forecast_time": forecast["dt_txt"]
        }

        # Save result in cache
        cache[key] = (time.time(), result)

        return result

    except requests.exceptions.Timeout:
        raise RuntimeError("Request timed out. Try again.")

    except requests.exceptions.ConnectionError:
        raise RuntimeError("No internet connection.")

    except requests.exceptions.HTTPError:
        raise RuntimeError("Weather service is unavailable.")

    except (KeyError, IndexError, TypeError):
        raise RuntimeError("Unexpected API response format.")


def show_weather():
    city = city_entry.get()

    try:
        data = get_weather(city)

        result_label.config(
            text=(
                f"Weather Report: {data['city']}\n\n"
                f"Temperature: {data['temperature']:.1f} °C\n"
                f"Humidity: {data['humidity']}%\n"
                f"Forecast: {data['description']}\n"
                f"Forecast Time: {data['forecast_time']}"
            ),
            fg="#14532d"
        )

    except (ValueError, RuntimeError) as error:
        messagebox.showerror("Weather App", str(error))


# Create GUI
root = tk.Tk()
root.title("Weather Forecast App")
root.geometry("430x390")
root.configure(bg="#eaf4ff")
root.resizable(False, False)

title = tk.Label(
    root,
    text="WEATHER FORECAST",
    font=("Arial", 20, "bold"),
    bg="#eaf4ff",
    fg="#164e83"
)
title.pack(pady=25)

instruction = tk.Label(
    root,
    text="Enter your city name:",
    font=("Arial", 12),
    bg="#eaf4ff"
)
instruction.pack()

city_entry = tk.Entry(
    root,
    font=("Arial", 14),
    justify="center",
    width=25
)
city_entry.pack(pady=12)
city_entry.bind("<Return>", lambda event: show_weather())

search_button = tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 12, "bold"),
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    command=show_weather,
    padx=20,
    pady=8
)
search_button.pack(pady=10)

result_label = tk.Label(
    root,
    text="Your weather information will appear here.",
    font=("Arial", 12),
    bg="#eaf4ff",
    fg="#334155",
    justify="center",
    wraplength=380
)
result_label.pack(pady=20)

footer = tk.Label(
    root,
    text="Powered by OpenWeather API",
    font=("Arial", 9),
    bg="#eaf4ff",
    fg="#64748b"
)
footer.pack(side="bottom", pady=12)

root.mainloop()
