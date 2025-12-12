import requests

def get_weather(city):
    url = f"https://wttr.in/{city}?format=j1"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            # Extract weather details
            current = data["current_condition"][0]
            temp = current["temp_C"]
            desc = current["weatherDesc"][0]["value"]
            humidity = current["humidity"]
            wind = current["windspeedKmph"]

            print(f"\n--- Weather Report for {city.title()} ---")
            print(f"Temperature: {temp}°C")
            print(f"Weather: {desc}")
            print(f"Humidity: {humidity}%")
            print(f"Wind Speed: {wind} km/h")
            print("-----------------------------------------\n")

        else:
            print("\nCity not found or service error\n")

    except Exception as e:
        print("\nSomething went wrong. Check your internet.\n")

def main():
    print("=== Weather App (No API Key Needed) ===")

    while True:
        city = input("\nEnter city name (or 'exit' to quit): ")

        if city.lower() == "exit":
            print("Exiting...")
            break

        get_weather(city)

if __name__ == "__main__":
    main()
