from django.urls import path

from .views import DepartamentoListAPIView

urlpatterns = [

    path(
        'departamentos/',
        DepartamentoListAPIView.as_view(),
        name='departamentos'
    ),

]