from rest_framework import serializers
from django.contrib.auth.models import User

from .models import Departamento
from .models import Empleado

class DepartamentoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Departamento
        fields = '__all__'

class EmpleadoSerializer(serializers.ModelSerializer):

    departamento_nombre = serializers.CharField(
        source='departamento.nombre',
        read_only=True
    )

    cargo_nombre = serializers.CharField(
        source='cargo.nombre',
        read_only=True
    )

    class Meta:
        model = Empleado
        fields = '__all__'

class UsuarioSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name'
        ]