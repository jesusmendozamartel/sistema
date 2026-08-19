from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .serializers import UsuarioSerializer
from rest_framework import filters
from rest_framework.filters import OrderingFilter

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Departamento
from .serializers import DepartamentoSerializer

from .models import Empleado
from .serializers import EmpleadoSerializer



class DepartamentoViewSet(viewsets.ModelViewSet):

    queryset = Departamento.objects.all()

    serializer_class = DepartamentoSerializer

    permission_classes = [
        IsAuthenticated
    ] 

class EmpleadoViewSet(viewsets.ModelViewSet):

    queryset = Empleado.objects.select_related(
        'departamento',
        'cargo'
    )

    serializer_class = EmpleadoSerializer

    permission_classes = [
        IsAuthenticated
    ] 

    filter_backends = [
        filters.SearchFilter,
        OrderingFilter,
    ]

    search_fields = [
        'nombres',
        'apellidos',
        'email'
    ]  

    ordering_fields = [
        'nombres',
        'apellidos',
        'fecha_creacion'
    ]     

class UsuarioActualAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        serializer = UsuarioSerializer(
            request.user
        )

        return Response(
            serializer.data
        )    