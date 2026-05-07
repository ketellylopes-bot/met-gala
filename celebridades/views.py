from django.shortcuts import render

# Create your views here.

def lista (request):
    return render(request, 'celebridades/lista.html')

def confirmarpresença(request):
    return render(request, 'celebridades/confirmarpresença.html')

def lookdetalhe(request): 
    return render(request, 'celebridades/lookdetalhe.html')

def celebridades(request):
    return render(request, 'celebridades')