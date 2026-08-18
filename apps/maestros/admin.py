from django.contrib import admin

from .models import Departamento
from .models import Cargo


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