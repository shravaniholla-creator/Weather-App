# 🌤️ Advanced Weather App

A Python-based weather application that displays real-time weather information using the OpenWeatherMap API.

## Features

- 🌍 Search weather by city name
- 🌡️ Current temperature in Celsius and Fahrenheit
- 💧 Humidity percentage
- 💨 Wind speed
- ☁️ Current weather condition
- 🖼️ Weather icons
- 🕐 Next 6 hours forecast
- 📅 5-day forecast
- 🔄 Celsius / Fahrenheit toggle
- ⚠️ Error handling for invalid cities, API errors, timeouts, and empty input
- 🖥️ User-friendly Tkinter GUI

## Technologies Used

- Python
- Tkinter
- Requests
- Pillow
- python-dotenv
- OpenWeatherMap API

## Installation

Clone the repository and install the required packages:

```bash
pip install -r requirements.txt

## Running the Application

Run the application using:

```bash
python advanced_weather.py

## API Key Setup

Create a `.env` file in the project folder and add:

OPENWEATHER_API_KEY=your_api_key_here

The `.env` file is excluded from GitHub using `.gitignore` to protect the API key.
