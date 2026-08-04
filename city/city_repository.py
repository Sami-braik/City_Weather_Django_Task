from .models import City

def get_latitude_and_longitude(city_name):
    city = City.objects.filter(city_name__iexact = city_name).first()
    if city is None:
        return None
    latitude = city.latitude
    longitude = city.longitude
    return (latitude,longitude)

def store_coordinates(city_name , latitude , longitude): 
        City.objects.create(
            city_name=city_name,
            latitude=latitude,
            longitude=longitude,
        )
      