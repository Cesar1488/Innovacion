from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name='home'),
    path('tienda/<int:id_tienda>/',views.detalle_tienda, name='detalle_tienda'),
    # Nuevas rutas
    path('onboarding/', views.formulario_onboarding, name='onboarding'),
    path('api/registrar-tienda/',views.registrar_tienda_async, name='registrar_tienda')
]
