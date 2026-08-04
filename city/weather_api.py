import requests

CURRENT_WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"
GEOCODING_API_URL ="https://geocoding-api.open-meteo.com/v1/search"

def get_current_weather(latitude , longitude):
    params={
        "latitude" :latitude,
        "longitude" : longitude,
        "current_weather": True 
    }
    response = requests.get(CURRENT_WEATHER_API_URL , params = params)
    weather_data = response.json()
    current_weather =  weather_data.get("current_weather")
    if current_weather is None:
        return None
    return {
        "temperature" : current_weather.get("temperature"),
        "time" : current_weather.get("time")
    }



def get_city_data(city_name):
    params={
        "name" : city_name,
        "count": 1
    }
    response = requests.get(GEOCODING_API_URL , params = params)
    data = response.json() 
    if "results" not in data or len(data["results"]) == 0:
         return None 

    city_data = data["results"][0]
    latitude = city_data.get("latitude")
    longitude = city_data.get("longitude")
    if latitude is None or longitude is None:
        return None
    return {
        "city_name": city_data.get("name", city_name),
        "latitude": latitude,
        "longitude": longitude,
    }