import requests

API_KEY = "ff06b569151dc756cb16529bf5637e7c"

while True:
    city = input("Enter city name (or type 'exit' to quit): ").strip()

    if city.lower() == "exit":
        print("Thank you for using the Weather App!")
        break

    if not city:
        print("Error: City name cannot be empty.")
        continue

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 401:
            print("Error: Invalid API key.")
            continue

        if response.status_code == 404:
            print("Error: City not found.")
            continue

        response.raise_for_status()

        data = response.json()

        temperature_c = data["main"]["temp"]
        temperature_f = (temperature_c * 9 / 5) + 32
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        print("\n========== WEATHER ==========")
        print("City:", data["name"])
        print(f"Temperature: {temperature_c:.1f} °C")
        print(f"Temperature: {temperature_f:.1f} °F")
        print(f"Humidity: {humidity}%")
        print("Condition:", condition.title())
        print(f"Wind Speed: {wind_speed} m/s")
        print("==============================\n")

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")

    except requests.exceptions.RequestException:
        print("Error: Unable to fetch weather data.")