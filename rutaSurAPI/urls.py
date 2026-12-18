"""
Rutas del proyecto rutaSurAPI.
"""
from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from taller.views import *

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/token/', TokenObtainPairView.as_view(), name='token'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('api/clientes/', ClienteMix.as_view(), name='cliente_list'),
    path('api/clientes/<int:pk>/', ClienteDetMix.as_view(), name='cliente_detail'),

    path('api/categorias/', CategoriaMix.as_view(), name='categoria_list'),
    path('api/categorias/<int:pk>/', CategoriaDetMix.as_view(), name='categoria_detail'),

    path('api/vehiculos/', VehiculoMix.as_view(), name='vehiculo_list'),
    path('api/vehiculos/<int:pk>/', VehiculoDetMix.as_view(), name='vehiculo_detail'),

    path('api/ordenes/', OrdenMix.as_view(), name='orden_list'),
    path('api/ordenes/<int:pk>/', OrdenDetMix.as_view(), name='orden_detail'),
]
