from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'categorias', CategoriaViewSet)
router.register(r'transacciones', TransaccionViewSet)
router.register(r'presupuestos', PresupuestoViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('balance/<int:user_id>/', balance_usuario),
    path('resumen/<int:user_id>/<int:mes>/<int:anio>/', resumen_financiero),
]