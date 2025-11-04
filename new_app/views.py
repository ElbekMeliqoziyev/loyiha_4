from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Loyiham ishlayapti")

def search(request):
    data = request.GET.get('q') 
    if not data :
        return HttpResponse("Hech nima yozilmadi")
    else:
        return HttpResponse(f"{data}ni qidirmoqdasiz")
    
