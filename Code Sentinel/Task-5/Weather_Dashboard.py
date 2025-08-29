# Task-5: Weather Dashboard

import requests

# -------------------------------
# Function to fetch weather data
# -------------------------------
def get_weather(city, api_key):
    # Base URL for OpenWeatherMap API
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    # Send GET request
    response = requests.get(url)
    
    if response.status_code != 200:
        print("⚠️ Failed to fetch data! Please check the city name or API key.")
        return None
    
    # Parse JSON response
    data = response.json()
    return data

# -------------------------------
# Function to display weather info
# -------------------------------
def display_weather(data, city):
    if not data:
        return
    
    # Extract required fields
    temp = data["main"]["temp"]          # Temperature in Celsius
    humidity = data["main"]["humidity"]  # Humidity %
    condition = data["weather"][0]["description"].title()  # Weather condition
    
    # Print weather details
    print(f"\n🌤 Weather in {city.title()} 🌤")
    print(f"🌡 Temperature: {temp}°C")
    print(f"💧 Humidity: {humidity}%")
    print(f"☁ Condition: {condition}")

# -------------------------------
# Main program
# -------------------------------
def main():
    # 👉 Replace with your own API key from https://openweathermap.org/api
    API_KEY = "3eeb75aaf38933a950a91b15017b2f38"  
    
    city = input("Enter city name: ")
    data = get_weather(city, API_KEY)
    display_weather(data, city)

if __name__ == "__main__":
    main()
