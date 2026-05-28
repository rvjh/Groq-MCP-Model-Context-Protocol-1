from datetime import datetime


def get_weather(city: str):

    weather_data = {
        "bangalore": "24°C Cloudy",
        "delhi": "38°C Sunny",
        "mumbai": "30°C Humid",
        "chennai": "32°C Hot"
    }

    result = weather_data.get(
        city.lower(),
        "Weather data not available"
    )

    return {
        "city": city,
        "weather": result
    }


def get_current_time(city: str):

    return {
        "city": city,
        "time": str(datetime.now())
    }