from django.db import models

# Create your models here.
class Cliente(models.Model):
    nombre=models.CharField(max_length=100)
    apellido=models.CharField(max_length=100)
    telefono=models.CharField(max_length=12)
    correo=models.CharField(max_length=100)
    fecha_registro=models.DecimalField(max_digits=6, decimal_places=2)

    def __str__ (self):
        return f'{self.nombre}'