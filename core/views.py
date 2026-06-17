from django.shortcuts import redirect, render, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.models import User
import json

# Importamos modelos
from .models import Tienda, Producto

# Create your views here.

# 1. Vista de la Vitrina Principal (Simulacion de la Home de PymeConecta)
def home(request):
    # Obtenemos todas las tiendas piloto activas de Puente Alto
    tiendas = Tienda.objects.all()

    # Enviamos las tiendas al HTML mediante el diccionario de contexto 
    context = {

        'tiendas':tiendas,
        'titulo_pagina':'PymeConecta - Marketplace Puente Alto'
    }
    return render(request, 'core/base.html', context)


# 2. Vista del Catalogo de una Tienda Especifica (Aislamiento de datos)
def detalle_tienda(request, id_tienda):

    # Buscamos la tienda por su ID explicito; si no existe, suelta un error 404 seguro 
    tienda = get_object_or_404(Tienda, pk=id_tienda)

    # Filtramos los productos que pertenecen EXCLUSIVAMENTE a esta tienda (Garantiza Blindaje)
    productos = Producto.objects.filter(tienda=tienda)
    print(productos)

    context = {
        'tienda':tienda,
        'productos':productos
    }
    return render(request, 'core/tienda.html', context)


# 3. Modulo de onboarding asincrono 

def formulario_onboarding(request):
    return render(request, 'core/onboarding.html')

# 4. Vista tecnica (API Endpoint) que procesa los datos en segundo plano (Peticion POST de JS)

def registrar_tienda_async(request):
    if request.method == 'POST':
        try:

            # Parseamos y decodificamos el payload JSON evniado por el Fetch de JS
            data = json.loads(request.body)

            username = data.get('username')
            nombre_tienda = data.get('nombre_tienda')
            rut = data.get('rut_comercial')

            # Control de seguridad y reglas de negocio en el ORM
            if Tienda.objects.filter(nombre_tienda=nombre_tienda).exists():
                return JsonResponse({
                    'estado':'error',
                    'mensaje':'El nombre de la tienda ya esta registrado en Puente Alto.'
                }, status=400)
            
            if Tienda.objects.filter(rut_comercial=rut).exists():
                return JsonResponse({
                    'estado':'error',
                    'mensaje':'Este RUT comercial ya tiene una tienda piloto asignada.'
                },status=400)
            


            # Proceso en cascada relacional 
            # 1. Creamos el usuario del ecosistema para accesos con privilegios(RBAC)
            nuevo_usuario = User.objects.create_user(username=username, password='PasswordPiloto123')

            # 2. Registramos e insertamos la nueva Tienda asociandola al usuario creado 
            nueva_tienda = Tienda.objects.create(
                administrador = nuevo_usuario,
                nombre_tienda=nombre_tienda,
                rut_comercial=rut
            )

            # Retornamos al estado de exito directo al DOM sin recargar la pestaña
            return JsonResponse({
                'status':'exito',
                'mensaje':f'¡Tienda "{nueva_tienda.nombre_tienda}" dada de alta exitosamente con ID {nueva_tienda.id_tienda}'
            })
        
        except Exception as e:
            # Captura generica de excepciones de base de datos o sintaxis
            return JsonResponse({
                'status':'error',
                'mensaje':f'Error interno en el servidor Django: {str(e)}'
            },status=500)
    return JsonResponse({
        'status':'error',
        'mensaje':'Metodo de transferencia HTTP no permitido. '
    }, status=405)
