from django.db import models

# Create your models here.
class Producto(models.Model):
    nombreProducto = models.CharField(max_length=50)
    precio = models.IntegerField(null=True)
    stock = models.IntegerField(null=True)
    descripcion = models.CharField(max_length=1150)
    imagen = models.CharField(max_length=500)
    calidadArmadura = models.CharField(max_length=50)