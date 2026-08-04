from .models import City
import requests
from . import city_repository 
from . import weather_api

def city_is_empty(city_name):
    return city_name is None or not city_name.strip()

def city_handler(city_name):

    if(city_is_empty(city_name)):
        return

    coordinates = city_repository.get_latitude_and_longitude(city_name)

    if coordinates is not None :
        latitude , longitude = coordinates
    else :
        coordinates = weather_api.get_city_data(city_name)
        if coordinates is None :
            return None 
        actual_city_name = coordinates.get("city_name")
        latitude = coordinates.get("latitude")
        longitude = coordinates.get("longitude")   
        city_repository.store_coordinates(actual_city_name , latitude , longitude)

    current_weather_data = weather_api.get_current_weather(latitude , longitude)
    return current_weather_data 