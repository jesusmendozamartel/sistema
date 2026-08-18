from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Departamento
from .serializers import DepartamentoSerializer


class DepartamentoListAPIView(APIView):

    def get(self, request):

        departamentos = Departamento.objects.all()

        serializer = DepartamentoSerializer(
            departamentos,
            many=True
        )

        return Response(serializer.data)