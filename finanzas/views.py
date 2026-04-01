from rest_framework import viewsets
from .models import Categoria, Transaccion, Presupuesto
from .serializers import CategoriaSerializer, TransaccionSerializer, PresupuestoSerializer

from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Sum

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class TransaccionViewSet(viewsets.ModelViewSet):
    queryset = Transaccion.objects.all()
    serializer_class = TransaccionSerializer


class PresupuestoViewSet(viewsets.ModelViewSet):
    queryset = Presupuesto.objects.all()
    serializer_class = PresupuestoSerializer

@api_view(['GET'])
def balance_usuario(request, user_id):
    ingresos = Transaccion.objects.filter(
        usuario_id=user_id,
        categoria__tipo='INGRESO'
    ).aggregate(Sum('monto'))['monto__sum'] or 0

    gastos = Transaccion.objects.filter(
        usuario_id=user_id,
        categoria__tipo='GASTO'
    ).aggregate(Sum('monto'))['monto__sum'] or 0

    return Response({
        "ingresos": ingresos,
        "gastos": gastos,
        "balance": ingresos - gastos
    })

@api_view(['GET'])
def resumen_financiero(request, user_id, mes, anio):
    gastos = Transaccion.objects.filter(
        usuario_id=user_id,
        categoria__tipo='GASTO',
        fecha__month=mes,
        fecha__year=anio
    )

    total_gastos = gastos.aggregate(Sum('monto'))['monto__sum'] or 0

    presupuestos = Presupuesto.objects.filter(
        usuario_id=user_id,
        mes=mes,
        anio=anio
    )

    total_presupuesto = presupuestos.aggregate(Sum('limite'))['limite__sum'] or 0

    return Response({
        "gasto_total": total_gastos,
        "presupuesto_total": total_presupuesto,
        "excedido": total_gastos > total_presupuesto
    })