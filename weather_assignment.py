import requests
import json

# Weather API URL
url = "https://wttr.in/Dhaka?format=j1"

# Send GET request
response = requests.get(url)

# Check response
if response.status_code == 200:

    # Retrieve JSON data
    data = json.loads(response.text)

    # Extract weather information
    city = data["nearest_area"][0]["areaName"][0]["value"]

    weather = data["current_condition"][0]

    temperature = weather["temp_C"]
    description = weather["weatherDesc"][0]["value"]
    humidity = weather["humidity"]
    wind_speed = weather["windspeedKmph"]

    # Display weather information
    print("Weather Information")
    print()
    print(f"City: {city}")
    print(f"Temperature: {temperature}°C")
    print(f"Weather: {description}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} km/h")

else:
    print("Failed to retrieve weather information.")