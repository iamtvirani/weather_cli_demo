import requests
import sys
from config import BASE_URL

def get_weather(city: str):
    url = f"{BASE_URL}/{city}?format=j1"
    response = requests.get(url)

    if response.status_code != 200:
        print("Error fetching weather data")
        return

    data = response.json()

    current = data["current_condition"][0]

    temp = current["temp_C"]
    humidity = current["humidity"]
    description = current["weatherDesc"][0]["value"]

    print("\n📍 City:", city)
    print("🌡️ Temperature:", temp, "°C")
    print("💧 Humidity:", humidity, "%")
    print("🌤️ Weather:", description)


def main():
    if len(sys.argv) < 2:
        print("Usage: python weather_cli.py <city>")
        return

    city = sys.argv[1]
    get_weather(city)


if __name__ == "__main__":
    main()