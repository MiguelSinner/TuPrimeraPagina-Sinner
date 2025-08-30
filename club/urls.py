from django.urls import path
from . import views
urlpatterns = [
    path('', views.jugador_listado, name='jugador_listado'),
    path('jugadores/nuevo/', views.jugador_crear, name='jugador_crear'),
]
