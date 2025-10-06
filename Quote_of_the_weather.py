import requests
import random

# === Configuration ===
WEATHER_API_KEY = "OpenWeatherMap_API"  # <-- Replace this
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
QUOTE_URL = "https://api.quotable.io/random"

# === Step 1: Get user input ===
location = input("Enter your city: ")

# === Step 2: Fetch weather data ===
params = {
    "q": location,
    "appid": WEATHER_API_KEY,
    "units": "metric"
}

response = requests.get(WEATHER_URL, params=params)
if response.status_code != 200:
    print("❌ Could not retrieve weather data. Check city name or API key.")
    exit()

weather_data = response.json()
weather_main = weather_data["weather"][0]["main"]
temperature = weather_data["main"]["temp"]

print(f"\n🌤 Weather in {location}: {weather_main}, {temperature}°C")

# === Step 3: Choose quote category based on weather ===
mood_map = {
    "Clear": ["happiness", "success", "inspiration"],
    "Clouds": ["reflection", "life"],
    "Rain": ["sadness", "perseverance"],
    "Drizzle": ["patience", "hope"],
    "Thunderstorm": ["strength", "bravery"],
    "Snow": ["peace", "kindness"],
    "Mist": ["mystery", "calm"]
}

mood = random.choice(mood_map.get(weather_main, ["life"]))

# === Step 4: Get a quote ===
quote_response = requests.get(QUOTE_URL, params={"tags": mood}, verify=False)
if quote_response.status_code != 200:
    print("\n⚠️ Could not fetch a quote. Try again later.")
    exit()

quote_data = quote_response.json()
quote = quote_data["content"]
author = quote_data["author"]

print(f"\n💬 Quote for this {weather_main.lower()} day:")
print(f"“{quote}” — {author}")
