from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from datetime import date


class Categoria(models.Model):
    TIPO_CHOICES = (
        ('INGRESO', 'Ingreso'),
        ('GASTO', 'Gasto'),
    )

    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)

    def __str__(self):
        return f"{self.nombre} ({self.tipo})"


class Transaccion(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateField()
    descripcion = models.CharField(max_length=255, blank=True)

    def clean(self):
        if self.monto <= 0:
            raise ValidationError("El monto debe ser mayor a 0")

        if self.fecha > date.today():
            raise ValidationError("La fecha no puede ser futura")

    def __str__(self):
        return f"{self.usuario} - {self.monto}"


class Presupuesto(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    limite = models.DecimalField(max_digits=10, decimal_places=2)
    mes = models.IntegerField()
    anio = models.IntegerField()

    def clean(self):
        if self.limite <= 0:
            raise ValidationError("El límite debe ser mayor a 0")

    def __str__(self):
        return f"{self.usuario} - {self.categoria} - {self.limite}"