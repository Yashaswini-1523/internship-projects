import json
import urllib.parse
import urllib.request
import urllib.error

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

def fetch_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "OIBSIP-BasicWeatherApp/1.0"})
    with urllib.request.urlopen(request, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))

def find_city(city):
    query = urllib.parse.urlencode({"name": city, "count": 1, "language": "en", "format": "json"})
    data = fetch_json(f"{GEOCODING_URL}?{query}")
    results = data.get("results", [])
    if not results:
        return None
    return results[0]

def get_weather(latitude, longitude):
    params = urllib.parse.urlencode({
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,wind_speed_10m",
        "timezone": "auto"
    })
    return fetch_json(f"{WEATHER_URL}?{params}")

def describe_weather(code):
    descriptions = {
        0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
        45: "Fog", 48: "Depositing rime fog",
        51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
        61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
        71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
        80: "Rain showers", 81: "Moderate rain showers", 82: "Violent rain showers",
        95: "Thunderstorm", 96: "Thunderstorm with hail", 99: "Thunderstorm with heavy hail"
    }
    return descriptions.get(code, "Weather condition unavailable")

def main():
    print("=" * 48)
    print("             BASIC WEATHER APP")
    print("=" * 48)
    city = input("Enter a city name: ").strip()
    if not city:
        print("Error: City name cannot be empty.")
        return

    try:
        place = find_city(city)
        if place is None:
            print("City not found. Please check the spelling and try again.")
            return

        weather = get_weather(place["latitude"], place["longitude"])
        current = weather["current"]
        celsius = current["temperature_2m"]
        fahrenheit = (celsius * 9 / 5) + 32
        location = ", ".join(filter(None, [place.get("name"), place.get("admin1"), place.get("country")]))

        print("\n--- CURRENT WEATHER ---")
        print("Location:", location)
        print(f"Temperature: {celsius:.1f} °C / {fahrenheit:.1f} °F")
        print("Humidity:", str(current["relative_humidity_2m"]) + "%")
        print("Condition:", describe_weather(current["weather_code"]))
        print("Wind speed:", str(current["wind_speed_10m"]) + " km/h")
        print("Updated at:", current.get("time", "Not available"))
    except urllib.error.HTTPError as error:
        print("Weather service error:", error.code)
    except urllib.error.URLError:
        print("Network error: Please check your internet connection.")
    except (KeyError, ValueError, TimeoutError, json.JSONDecodeError):
        print("Unable to read weather data. Please try again later.")

if __name__ == "__main__":
    main()
