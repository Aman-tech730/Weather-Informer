import requests

# api key 
api_key = "c162ea4b7d8a37743dc2b6b33269b0a8"

while True:
    city = input("Enter city name: ")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"   # metric = celsius
    }

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code == 200:
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        temp_min = data["main"]["temp_min"]
        temp_max = data["main"]["temp_max"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        main_condition = data["weather"][0]["main"]  # e.g. Rain, Clear, Clouds
        wind_speed = data["wind"]["speed"]

        # emoji based on condition
        if main_condition == "Clear":
            emoji = "☀️"
        elif main_condition == "Clouds":
            emoji = "☁️"
        elif main_condition == "Rain":
            emoji = "🌧️"
        elif main_condition == "Drizzle":
            emoji = "🌦️"
        elif main_condition == "Thunderstorm":
            emoji = "⛈️"
        elif main_condition == "Snow":
            emoji = "❄️"
        elif main_condition in ["Mist", "Fog", "Haze"]:
            emoji = "🌫️"
        else:
            emoji = "🌡️"

        print("=" * 35)
        print(f"  {emoji}  WEATHER REPORT - {city.upper()}")
        print("=" * 35)
        print(f" Condition     : {description.title()} {emoji}")
        print(f" Temperature   : {temp} C 🌡️")
        print(f" Feels Like    : {feels_like} C")
        print(f" High / Low    : {temp_max} C / {temp_min} C")
        print(f" Humidity      : {humidity} % 💧")
        print(f" Wind Speed    : {wind_speed} m/s 💨")
        print("=" * 35)

    elif response.status_code == 404:
        print("City not found, check spelling ❌")

    else:
        print("Something went wrong, status code:", response.status_code)

    # ask if user wants to check another city
    choice = input("You want to check more city Temperature yes/no: ")
    if choice.lower() != "yes":
        print("Okay, exiting. Have a nice day!")
        break

