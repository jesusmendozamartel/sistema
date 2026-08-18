from django.db import models


class Departamento(models.Model):

    nombre = models.CharField(
        max_length=100,
        unique=True
    )

    activo = models.BooleanField(
        default=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        db_table = 'departamento'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Cargo(models.Model):

    nombre = models.CharField(
        max_length=100,
        unique=True
    )

    activo = models.BooleanField(
        default=True
    )

    class Meta:
        db_table = 'cargo'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre