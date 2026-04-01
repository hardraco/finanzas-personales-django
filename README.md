# Sistema de Finanzas Personales - Django

## Descripción
API REST desarrollada con Django y Django REST Framework para la gestión de finanzas personales.

Permite registrar ingresos, gastos, presupuestos y obtener reportes financieros.

---

## Tecnologías
- Python
- Django
- Django REST Framework
- SQLite

---

## Modelos
- Categoria
- Transaccion
- Presupuesto

---

## Endpoints principales

### CRUD
- /api/categorias/
- /api/transacciones/
- /api/presupuestos/

### Custom APIs
- /api/balance/{user_id}/
- /api/resumen/{user_id}/{mes}/{anio}/

---

## Instalación

```bash
git clone https://github.com/hardraco/finanzas-personales-django.git
cd proyecto
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver