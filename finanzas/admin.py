from django.contrib import admin
from .models import Categoria, Transaccion, Presupuesto

admin.site.register(Categoria)
admin.site.register(Transaccion)
admin.site.register(Presupuesto)