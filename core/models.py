from django.db import models
from django.contrib.auth.models import User

# Create your models here.


#Entidad 1: Tienda (SaaS Multi-tenant)

class Tienda(models.Model):
    # Relacionamos la tienda a un usuario administrador (Emprendedor)
    id_tienda = models.AutoField(primary_key=True)
    administrador = models.OneToOneField(User, on_delete=models.CASCADE, related_name='tienda')
    nombre_tienda = models.CharField(max_length=100, unique=True)
    rut_comercial = models.CharField(max_length=12, unique=True)
    fecha_creacion = models.DateTimeField(models.DateTimeField(auto_now_add=True))

    def __str__(self):
        return f'{self.nombre_tienda}'
    

#Entidad 2: Producto (Relacion Uno a Muchos con Tienda)
class Producto(models.Model):
    id_producto = models.AutoField(primary_key=True)
    # Si la tienda se borra, se borran sus productos en cascada
    tienda = models.ForeignKey(Tienda, on_delete=models.CASCADE, related_name='productos')
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.IntegerField() # manejo en pesos chilenos 
    stock = models.PositiveIntegerField()
    imagen_url = models.URLField() # para oprtimizar assets con Lazy Loading

    def __str__(self):
        return f'{self.nombre} - {self.tienda.nombre_tienda}'


# Orden / Pedido (Manejo de estados para Webhooks)
class Orden(models.Model):
    ESTADOS_PAGO = [
        ('PENDIENTE', 'Pendiente de Pago'),
        ('RECHAZADO', 'Transaccion Rechazada'),
        ('APROBADO', 'Pago Confirmado via FLOW'),

    ]
    id_orden = models.AutoField(primary_key=True)
    tienda = models.ForeignKey(Tienda, on_delete=models.CASCADE, related_name='ordenes')
    comprador_mail = models.EmailField()
    monto_total = models.IntegerField()
    estado = models.CharField(max_length=20, choices=ESTADOS_PAGO, default='PENDIENTE') 
    token_transaccion = models.CharField(max_length=255, blank=True, null=True) # Token Bearer JWT de control
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Orden #{self.id_orden} - {self.tienda.nombre_tienda} ({self.estado})'
    