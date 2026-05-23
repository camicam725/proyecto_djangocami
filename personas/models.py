from django.db import models
class Persona(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Mascota(models.Model):
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50)

    persona = models.ForeignKey(
        Persona,
        on_delete=models.CASCADE,
        related_name='mascotas'
    )

    def __str__(self):
        return self.nombre