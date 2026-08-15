import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
current_temperature_c = 0
current_temperature_f = 0

# Function to get weather
def get_weather():
    city = city_entry.get().strip()

    # Check empty input
    if not city:
        messagebox.showerror("Error", "Please enter a city name.")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code == 401:
            messagebox.showerror(
                "Error",
                "Invalid API key."
            )
            return

        if response.status_code == 404:
            messagebox.showerror(
                "Error",
                "City not found."
            )
            return

        response.raise_for_status()

        data = response.json()

        # Extract weather information
        global current_temperature_c, current_temperature_f

        current_temperature_c = data["main"]["temp"]
        current_temperature_f = (current_temperature_c * 9 / 5) + 32
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]
        icon_code = data["weather"][0]["icon"]

        icon_url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"

        icon_response = requests.get(icon_url, timeout=10)

        icon_image = Image.open(BytesIO(icon_response.content))
        icon_image = icon_image.resize((100, 100))

        weather_icon = ImageTk.PhotoImage(icon_image)

        icon_label.config(image=weather_icon)
        icon_label.image = weather_icon


        # Display results
        city_result_label.config(
            text=f"📍 {data['name']}"
        )

        temperature_label.config(
           text=f"🌡️ {current_temperature_c:.1f} °C"
)
        condition_label.config(
            text=f"☁️ {condition.title()}"
        )

        humidity_label.config(
            text=f"💧 Humidity: {humidity}%"
        )

        wind_label.config(
            text=f"💨 Wind Speed: {wind_speed} m/s"
        )
        get_hourly_forecast(city)
        get_daily_forecast(city)
    

    except requests.exceptions.Timeout:
        messagebox.showerror(
            "Error",
            "Request timed out. Please try again."
        )

    except requests.exceptions.ConnectionError:
        messagebox.showerror(
            "Error",
            "No internet connection."
        )

    except requests.exceptions.RequestException:
        messagebox.showerror(
            "Error",
            "Unable to fetch weather data."
        )
def get_hourly_forecast(city):
    forecast_url = "https://api.openweathermap.org/data/2.5/forecast"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(
        forecast_url,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    # Remove old forecast
    for widget in hourly_frame.winfo_children():
        widget.destroy()

    # Display 6 forecast entries
    for item in data["list"][:6]:

        time = item["dt_txt"]
        temperature = item["main"]["temp"]
        condition = item["weather"][0]["description"]

        forecast_text = (
            f"{time[11:16]}   "
            f"{temperature:.1f}°C   "
            f"{condition.title()}"
        )

        label = tk.Label(
              hourly_frame,
              text=forecast_text,
              font=("Arial", 10),
              padx=10,
              pady=5
)

        label.pack(side="left") 

def get_daily_forecast(city):
    forecast_url = "https://api.openweathermap.org/data/2.5/forecast"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(
        forecast_url,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    # Clear old daily forecast
    for widget in daily_frame.winfo_children():
        widget.destroy()

    daily_data = {}

    for item in data["list"]:
        date = item["dt_txt"].split(" ")[0]

        if date not in daily_data:
            daily_data[date] = item

    # Display 5 days
    for date, item in list(daily_data.items())[:5]:

        temperature = item["main"]["temp"]
        condition = item["weather"][0]["description"]

        forecast_text = (
            f"{date}\n"
            f"{temperature:.1f}°C\n"
            f"{condition.title()}"
        )

        label = tk.Label(
            daily_frame,
            text=forecast_text,
            font=("Arial", 10),
            padx=10,
            pady=5
        )

        label.pack(side="left")
def show_celsius():
    temperature_label.config(
        text=f"🌡️ {current_temperature_c:.1f} °C"
    )


def show_fahrenheit():
    temperature_label.config(
        text=f"🌡️ {current_temperature_f:.1f} °F"
    )
# =========================
# CREATE GUI
# =========================

root = tk.Tk()

root.title("Weather App")
root.geometry("700x800")

# Heading
title_label = tk.Label(
    root,
    text="🌤️ Weather App",
    font=("Arial", 24, "bold")
)

title_label.pack(pady=20)

# City input label
city_label = tk.Label(
    root,
    text="Enter City Name:",
    font=("Arial", 12)
)

city_label.pack()

# City input box
city_entry = tk.Entry(
    root,
    width=30,
    font=("Arial", 14)
)

city_entry.pack(pady=10)

# Get Weather button
get_weather_button = tk.Button(
    root,
    text="Get Weather",
    font=("Arial", 12, "bold"),
    command=get_weather
)

get_weather_button.pack(pady=10)

# Results panel
result_frame = tk.Frame(root)

result_frame.pack(pady=30)

# City result
city_result_label = tk.Label(
    result_frame,
    text="📍 City",
    font=("Arial", 20, "bold")
)

city_result_label.pack(pady=10)
icon_label = tk.Label(
    result_frame,
    text=""
)

icon_label.pack(pady=5)

# Temperature
temperature_label = tk.Label(
    result_frame,
    text="🌡️ Temperature: --",
    font=("Arial", 16)
)

temperature_label.pack(pady=8)

# Condition
condition_label = tk.Label(
    result_frame,
    text="☁️ Condition: --",
    font=("Arial", 14)
)

condition_label.pack(pady=8)

# Humidity
humidity_label = tk.Label(
    result_frame,
    text="💧 Humidity: --",
    font=("Arial", 14)
)

humidity_label.pack(pady=8)

# Wind
wind_label = tk.Label(
    result_frame,
    text="💨 Wind Speed: --",
    font=("Arial", 14)
)

wind_label.pack(pady=8)
unit_frame = tk.Frame(root)
unit_frame.pack(pady=10)

celsius_button = tk.Button(
    unit_frame,
    text="°C",
    font=("Arial", 11, "bold"),
    command=show_celsius
)

celsius_button.pack(side="left", padx=5)

fahrenheit_button = tk.Button(
    unit_frame,
    text="°F",
    font=("Arial", 11, "bold"),
    command=show_fahrenheit
)

fahrenheit_button.pack(side="left", padx=5)

# Hourly forecast title
hourly_title = tk.Label(
    root,
    text="🕐 Next 6 Hours",
    font=("Arial", 16, "bold")
)

hourly_title.pack(pady=10)

# Hourly forecast panel
hourly_frame = tk.Frame(root)

hourly_frame.pack(pady=5)

# Daily forecast title
daily_title = tk.Label(
    root,
    text="📅 5-Day Forecast",
    font=("Arial", 16, "bold")
)

daily_title.pack(pady=10)

# Daily forecast panel
daily_frame = tk.Frame(root)

daily_frame.pack(pady=5)
# Start application
root.mainloop()