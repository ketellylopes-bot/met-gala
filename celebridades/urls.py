from django.urls import path

app_name='celebridades'

from .views import celebridades, lista, confirmarpresença, lookdetalhe

urlpatterns = [
    path('', celebridades, name= 'celebridades'),
    path('lista/', lista, name='lista'),
    path('confirmarpresença/', confirmarpresença, name='confirmarpresença'),
    path('lookdetalhe/', lookdetalhe, name='lookdetalhe' ),

]