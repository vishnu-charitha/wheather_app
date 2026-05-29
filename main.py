import requests

# Paste your API key here
API_KEY = "a4658028a7ff249e6e382236f80f6130"


def get_weather(city):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    try:
        response = requests.get(url)
        data = response.json()

        # Show actual API response (debugging)
        print(data)

        if response.status_code != 200:
            print(f"\n❌ Error: {data.get('message')}")
            return

        city_name = data["name"]
        country = data["sys"]["country"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather_condition = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        print("\n" + "=" * 40)
        print(f"🌍 Weather in {city_name}, {country}")
        print("=" * 40)
        print(f"🌡 Temperature : {temperature}°C")
        print(f"💧 Humidity    : {humidity}%")
        print(f"☁ Condition   : {weather_condition.title()}")
        print(f"💨 Wind Speed  : {wind_speed} m/s")
        print("=" * 40)

    except Exception as e:
        print(f"Error: {e}")


print("====== WEATHER APP ======")
city = input("Enter city name: ").strip()
get_weather(city)