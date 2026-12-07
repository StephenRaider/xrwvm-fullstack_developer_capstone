from django.db import models
from django.utils.timezone import now
from django.core.validators import MaxValueValidator, MinValueValidator


class CarMake(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    country = models.CharField(max_length=100, blank=True, default="")

    def __str__(self):
        return self.name


class CarModel(models.Model):
    # Many-to-one: one car make has many car models
    car_make = models.ForeignKey(CarMake, on_delete=models.CASCADE)
    # Refers to a dealer stored in the Mongo database
    dealer_id = models.IntegerField(null=True, blank=True)
    name = models.CharField(max_length=100)
    SEDAN = 'Sedan'
    SUV = 'SUV'
    WAGON = 'Wagon'
    CAR_TYPES = [(SEDAN, 'Sedan'), (SUV, 'SUV'), (WAGON, 'Wagon')]
    type = models.CharField(max_length=10, choices=CAR_TYPES, default=SUV)
    year = models.IntegerField(
        default=2023,
        validators=[MaxValueValidator(2023), MinValueValidator(2015)])
    created_at = models.DateTimeField(default=now)

    def __str__(self):
        return self.car_make.name + " " + self.name
