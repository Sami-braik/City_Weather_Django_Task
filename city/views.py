from django.shortcuts import render
from django.http import JsonResponse
from .models import City
import requests

# Create your views here.

CURRENT_WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"
GEOCODING_API_URL ="https://geocoding-api.open-meteo.com/v1/search"

def home_page(request):
    return render(
        request,
        "index.html",
    )




def get_latitude_and_longitude(city_name):
    city = City.objects.filter(city_name__iexact = city_name).first()
    if city is None:
        return None
    latitude = city.latitude
    longitude = city.longitude
    return (latitude,longitude)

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



def get_city_data_from_api(city_name):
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

def store_coordinates_in_database(city_name , latitude , longitude): 
        City.objects.create(
            city_name=city_name,
            latitude=latitude,
            longitude=longitude,
        )
def city_is_empty(city_name):
    if city_name.strip() is None:
        return True
    else:
        return False    

def city_handler(city_name):

    if(city_is_empty(city_name)):
        return

    coordinates = get_latitude_and_longitude(city_name)
    if coordinates is not None :
        latitude , longitude = coordinates
        current_weather_data = get_current_weather(latitude , longitude)
        return current_weather_data 
    else :
        coordinates = get_city_data_from_api(city_name)
        if coordinates is None :
            return None 
        actual_city_name = coordinates.get("city_name")
        latitude = coordinates.get("latitude")
        longitude = coordinates.get("longitude")   
        store_coordinates_in_database(actual_city_name , latitude , longitude)
        current_weather_data = get_current_weather(latitude , longitude)
        return current_weather_data 





def weather_view(request):
    city_name = request.GET.get("city")

    if city_is_empty(city_name):
        return JsonResponse(
            {
                "success": False,
                "message": "City name is required.",
            },
            status=400,
        )

    weather_data = city_handler(city_name)

    if weather_data is None:
        return JsonResponse(
            {
                "success": False,
                "message": "City or weather data was not found.",
            },
            status=404,
        )

    return JsonResponse(
        {
            "success": True,
            "city": city_name.strip(),
            "weather": weather_data,
        },
        status=200,
    )

