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

class Empleado(models.Model):

    nombres = models.CharField(
        max_length=150
    )

    apellidos = models.CharField(
        max_length=150
    )

    email = models.EmailField(
        unique=True
    )

    departamento = models.ForeignKey(
        Departamento,
        on_delete=models.PROTECT,
        related_name='empleados'
    )

    cargo = models.ForeignKey(
        Cargo,
        on_delete=models.PROTECT,
        related_name='empleados'
    )

    activo = models.BooleanField(
        default=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        db_table = 'empleado'
        ordering = ['apellidos', 'nombres']

    def __str__(self):
        return f'{self.apellidos}, {self.nombres}'
        