from django.urls import path
from . import views

urlpatterns = [ 
    
path("home/", views.saludo),

path("landing/", views.landin),

path("view/", views.vista),

path("pestana", views.pestania),
path("principal", views.primeraVista),
path("tienda", views.terceraVista),
]
