# Task 4 — Basic Weather App

**Track:** Python Programming  
**Tier:** Beginner

## Objective
Fetch and display current weather information for a city entered by the user.

## Features
- Accepts a city name and rejects empty input.
- Looks up the city coordinates.
- Fetches current weather data from the Open-Meteo API (an equivalent free weather API).
- Displays temperature in Celsius and Fahrenheit, humidity, condition and wind speed.
- Handles unknown cities, network errors and service errors.

## Requirements
- Python 3.8 or later
- Internet connection
- No API key and no third-party Python packages

## Run
```bash
python weather_app.py
```

## API
- Open-Meteo Geocoding API: https://geocoding-api.open-meteo.com/
- Open-Meteo Forecast API: https://open-meteo.com/

Weather results depend on the API's availability and the location returned by geocoding.
