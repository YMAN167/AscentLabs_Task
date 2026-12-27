import requests
weather_codes = {
    0: "Clear sky ",
    1: "Mainly clear ",
    2: "Partly cloudy",
    3: "Overcast ",
    45: "Fog ",
    48: "Depositing rime fog ",
    51: "Light drizzle ",
    53: "Moderate drizzle ",
    55: "Dense drizzle ",
    61: "Slight rain ",
    63: "Moderate rain ",
    65: "Heavy rain ",
    71: "Slight snowfall ",
    73: "Moderate snowfall ",
    75: "Heavy snowfall ",
    80: "Rain showers ",
    81: "Moderate rain showers ",
    82: "Violent rain showers ",
    95: "Thunderstorm ",
    96: "Thunderstorm with hail ",
    99: "Heavy thunderstorm with hail "
}

def get_weather(city):

    try:
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        geo_response = requests.get(
            geo_url, params=geo_params, timeout=10
        )
        geo_response.raise_for_status()

        geo_data = geo_response.json()

        if "results" not in geo_data:
            print("\nCity not found. Please try again.")
            return

        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        city_name = location["name"]
        country = location.get("country", "Unknown")

        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "weather_code",
                "wind_speed_10m"
            ],
            "timezone": "auto"
        }

        weather_response = requests.get(
            weather_url, params=weather_params, timeout=10
        )
        weather_response.raise_for_status()

        weather_data = weather_response.json()

        current = weather_data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        feels_like = current["apparent_temperature"]
        wind_speed = current["wind_speed_10m"]
        code = current["weather_code"]

        condition = weather_codes.get(
            code, "Unknown weather condition"
        )

        print("\n" + "=" * 40)
        print("        LIVE WEATHER REPORT")
        print("=" * 40)

        print(f"City          : {city_name}")
        print(f"Country       : {country}")
        print(f"Temperature   : {temperature} °C")
        print(f"Feels Like    : {feels_like} °C")
        print(f"Humidity      : {humidity}%")
        print(f"Wind Speed    : {wind_speed} km/h")
        print(f"Conditions    : {condition}")

        print("=" * 40)

    except requests.exceptions.RequestException as e:
        print("Network error:", e)

    except (KeyError, IndexError, ValueError):
        print("Unable to retrieve weather information.")


print("================================")
print("       LIVE WEATHER CHECK")
print("================================")

city = input("Enter city name: ")

get_weather(city)