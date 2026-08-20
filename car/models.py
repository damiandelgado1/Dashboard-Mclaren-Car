from django.db import models


# Data and Specifications of the Car
class Car(models.Model):
    brand = models.CharField(max_length=50, verbose_name="Marca del Auto")
    model = models.CharField(max_length=100, verbose_name="Model del Auto")
    description = models.TextField(verbose_name="Descripcion del Auto")
    motor = models.CharField(max_length=150, verbose_name="Motor del Auto")
    dimenssion = models.TextField(verbose_name="Dimensiones del Auto")
    weight = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Peso del Auto")
    tank = models.IntegerField(verbose_name="Maletero")
    consumption = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Consumo del Auto")
    external_color = models.CharField(max_length=20, verbose_name="Color exterior")
    internal_color = models.CharField(max_length=20, verbose_name="Color interior")
    stock = models.IntegerField(verbose_name="Stock disponible")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Precio del Auto")

    def __str__(self):
        return f"{self.brand} {self.model}"

    class Meta:
        verbose_name = "cars"
        verbose_name_plural = "car"