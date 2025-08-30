from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Jugador
from django import forms
class JugadorForm(forms.ModelForm):
    class Meta:
        model = Jugador
        fields = ('categoria',)
def jugador_listado(request):
    jugadores = Jugador.objects.all().select_related('user')
    return render(request, 'club/listado.html', {'jugadores': jugadores})
def jugador_crear(request):
    if request.method == 'POST':
        uform = UserCreationForm(request.POST)
        jform = JugadorForm(request.POST)
        if uform.is_valid() and jform.is_valid():
            user = uform.save()
            jugador = jform.save(commit=False)
            jugador.user = user
            jugador.save()
            return redirect('jugador_listado')
    else:
        uform = UserCreationForm(); jform = JugadorForm()
    return render(request, 'club/crear.html', {'uform': uform,'jform': jform})
