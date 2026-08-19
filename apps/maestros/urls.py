from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    DepartamentoViewSet,
    EmpleadoViewSet,
    UsuarioActualAPIView,
)

router = DefaultRouter()

router.register(
    'departamentos',
    DepartamentoViewSet,
    basename='departamento'
)

router.register(
    'empleados',
    EmpleadoViewSet,
    basename='empleado'
)

urlpatterns = router.urls + [

    path(
        'me/',
        UsuarioActualAPIView.as_view(),
        name='usuario_actual'
    ),

]