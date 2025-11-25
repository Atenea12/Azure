from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def saludo(request):
    return HttpResponse("Hola Mundo")

def landin(request):
    return HttpResponse("Hola Mor")

def vista(request):
    return HttpResponse("HHTCHHR")

def pestania(request):
    return HttpResponse("AKI TOY")

def primeraVista(request):
    return render(request,'4-index.html')

def segundaVista(request):
    return render(request, 'info.html')

def terceraVista(request):
    return render(request, 'shop.html')