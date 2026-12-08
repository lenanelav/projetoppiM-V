from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

# Create your models here.
class Perfil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    telefone = models.CharField(max_length=20, blank=True, null=True)
    biografia = models.TextField(blank=True, null=True)
    foto = models.ImageField(upload_to='fotos_perfil/', blank=True, null=True)

    def __str__(self):
        return f'Perfil de {self.user.username}'
    
class Curtida(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='curtidas'
    )
    filme = models.ForeignKey(
        'filmes.Filme', on_delete=models.CASCADE, related_name='curtidas'
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em']
        constraints = [
            models.UniqueConstraint(
                fields=['usuario', 'filme'], name='curtida_unica_usuario_filme'
            )
        ]

    def __str__(self):
        return f'{self.usuario} curtiu {self.filme}'