# Task 6: Live Weather Check

## 1. Overview and Objective

A command-line weather lookup tool that fetches real-time weather conditions for any city using the public Open-Meteo APIs (no API key required). The objective is to practice making HTTP requests with the `requests` library, passing query parameters, parsing JSON responses, mapping API codes to readable text, and handling network or data errors gracefully.

## 2. Features and Functionality

- Resolves a user-entered city name to geographic coordinates (`latitude`, `longitude`) via the Open-Meteo Geocoding API.
- Fetches current weather metrics from the Open-Meteo Forecast API:
  - Temperature (`temperature_2m`, °C)
  - Feels-like / apparent temperature (`apparent_temperature`, °C)
  - Relative humidity (`relative_humidity_2m`, %)
  - Wind speed (`wind_speed_10m`, km/h)
  - Weather condition description mapped from 21 WMO weather codes
- Displays a formatted report with city, country, and all retrieved metrics.
- Handles missing cities, HTTP/network errors, and malformed/missing response fields.

## 3. Concepts and Python Topics Demonstrated

- Third-party HTTP client usage (`requests.get`, `params`, `timeout`, `raise_for_status()`)
- Working with REST APIs and JSON parsing (`.json()`)
- Dictionary lookup with default fallback values (`.get()`)
- Exception handling (`requests.exceptions.RequestException`, `KeyError`, `IndexError`, `ValueError`)
- Formatted output with f-strings and string alignment

## 4. Technologies Used

- Python 3
- Third-party package: [`requests`](https://pypi.org/project/requests/)
- External APIs:
  - Open-Meteo Geocoding API (`https://geocoding-api.open-meteo.com/v1/search`)
  - Open-Meteo Forecast API (`https://api.open-meteo.com/v1/forecast`)

## 5. Project Structure

```text
Task6/
├── Task6.py
└── README.md
```

## 6. How the Program Works

1. The script defines a `weather_codes` dictionary mapping 21 WMO weather codes (`0` through `99`) to human-readable descriptions.
2. It prints a banner and prompts the user to enter a city name.
3. `get_weather(city)` calls the Open-Meteo Geocoding API (`count=1`, `language="en"`, `format="json"`, `timeout=10`).
   - If `"results"` is missing from the JSON response, it prints `"City not found. Please try again."` and returns.
   - Otherwise, it reads `latitude`, `longitude`, `name`, and `country` (defaulting to `"Unknown"`) from `geo_data["results"][0]`.
4. It then calls the Open-Meteo Forecast API with those coordinates and `timezone="auto"`, requesting the five current weather fields (`timeout=10`).
5. The WMO `weather_code` is mapped using `weather_codes.get(code, "Unknown weather condition")`.
6. The formatted weather report is printed inside a bordered block.
7. Any `RequestException` prints `"Network error: ..."`, and any `(KeyError, IndexError, ValueError)` prints `"Unable to retrieve weather information."`.

## 7. Instructions to Run the Program

Install the required `requests` package first:

```bash
pip install requests
```

Python is an interpreted language, so no separate compilation step is required. From the repository root:

```bash
cd Task6
python Task6.py
```

*(On systems where Python 3 is mapped to `python3`, run `python3 Task6.py`.)*

## 8. Sample Input and Output

```text
================================
       LIVE WEATHER CHECK
================================
Enter city name: Bengaluru

========================================
        LIVE WEATHER REPORT
========================================
City          : Bengaluru
Country       : India
Temperature   : 26.4 °C
Feels Like    : 27.1 °C
Humidity      : 58%
Wind Speed    : 11.2 km/h
Conditions    : Partly cloudy
========================================
```

*(Output values are illustrative; live values depend on current weather at the time of execution.)*

## 9. Important Implementation Details

- **External dependency & internet required:** Unlike the other tasks, this script requires the third-party `requests` package and an active internet connection.
- **No API key required:** Open-Meteo's geocoding and forecast endpoints are called without authentication.
- **Single-match geocoding:** Setting `count=1` uses only the top search result returned by Open-Meteo, so ambiguous city names may resolve to an unexpected country or region.
- **Single-run script:** The program checks one city per run and exits (no loop).
- **WMO code coverage:** 21 specific weather codes are mapped (`0, 1, 2, 3, 45, 48, 51, 53, 55, 61, 63, 65, 71, 73, 75, 80, 81, 82, 95, 96, 99`); any other code displays `"Unknown weather condition"`. Several strings in `weather_codes` contain a trailing space.
- **Timeout:** Both HTTP requests enforce a 10-second timeout (`timeout=10`).
- **No `__main__` guard:** Importing `Task6.py` immediately prompts for a city and calls `get_weather()`.
