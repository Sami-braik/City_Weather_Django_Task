from django.shortcuts import render
from django.http import JsonResponse
from .models import City
from . import weather_service 
# Create your views here.




def home_page(request):
    return render(
        request,
        "index.html",
    )

def weather_view(request):
    city_name = request.GET.get("city")

    if weather_service.city_is_empty(city_name):
        return JsonResponse(
            {
                "success": False,
                "message": "City name is required.",
            },
            status=400,
        )

    weather_data = weather_service.city_handler(city_name)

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

