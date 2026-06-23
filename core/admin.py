from django.contrib import admin

# Register your models here.
from .models import Tienda, Producto, Orden


# Registramos cada modelo para que apaarezca en el panel de control 
admin.site.register(Tienda)
admin.site.register(Producto)
admin.site.register(Orden)