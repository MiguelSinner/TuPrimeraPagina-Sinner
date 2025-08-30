from django.db import models
from django.contrib.auth.models import User
class Jugador(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil_jugador')
    categoria = models.CharField(max_length=50, blank=True)
    def __str__(self):
        return self.user.username
