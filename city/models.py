from django.db import models

# Create your models here.
class City(models.Model):
    city_name=models.CharField(max_length = 255 , unique = True)
    latitude=models.DecimalField(max_digits = 9 , decimal_places = 7 )
    longitude=models.DecimalField(max_digits = 9 , decimal_places = 7 )


    def __str__(self):
        return self.city_name