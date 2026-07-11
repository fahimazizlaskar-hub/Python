# 2c099e0f0f3bc1a5c2f7e7a6cdb0ef77
API_KEY = "YOUR_API_KEY"

while True:

    city = input("\nEnter city name (or type 'exit'): ")

    if city.lower() == "exit":
        print("Thank you for using the Weather App!")
        break

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            print("❌ City not found.")
            continue

        print("\n========== WEATHER REPORT ==========")
        print("City        :", data["name"])
        print("Country     :", data["sys"]["country"])
        print("Temperature :", data["main"]["temp"], "°C")
        print("Feels Like  :", data["main"]["feels_like"], "°C")
        print("Humidity    :", data["main"]["humidity"], "%")
        print("Pressure    :", data["main"]["pressure"], "hPa")
        print("Weather     :", data["weather"][0]["description"].title())
        print("Wind Speed  :", data["wind"]["speed"], "m/s")
        print("====================================")

    except Exception as e:
        print("Error:", e)