from django.contrib import admin

from .models import Departamento
from .models import Cargo
from .models import Empleado

@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'nombre',
        'activo',
        'fecha_creacion'
    )

    search_fields = (
        'nombre',
    )

    list_filter = (
        'activo',
    )

    ordering = (
        'nombre',
    )


@admin.register(Cargo)
class CargoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'nombre',
        'activo'
    )

    search_fields = (
        'nombre',
    )

    list_filter = (
        'activo',
    )

    ordering = (
        'nombre',
    )

@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'apellidos',
        'nombres',
        'email',
        'departamento',
        'cargo',
        'activo'
    )

    search_fields = (
        'nombres',
        'apellidos',
        'email'
    )

    list_filter = (
        'departamento',
        'cargo',
        'activo'
    )

    ordering = (
        'apellidos',
        'nombres'
    )    