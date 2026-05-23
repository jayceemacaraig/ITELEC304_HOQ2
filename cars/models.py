from django.db import models

# Create your models here.
class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    price = models.FloatField()


    def vehicle_info(self):
        print(f"{self.brand} costs ${self.price}")
    

class Car(Vehicle):
    doors = models.IntegerField()

    def vehicle_info(self):
        print(f"{self.brand} Car with {self.doors} doors costs ${self.price}")


class Motorcycle(Vehicle):
    helmet_included = models.BooleanField()

    def vehicle_info(self):
        print(f"{self.brand} Motorcycle costs ${self.price}")