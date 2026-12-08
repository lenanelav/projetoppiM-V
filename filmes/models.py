import re
from urllib.parse import urlparse, parse_qs # para extrair o ID do vídeo do YouTube a partir da URL

from django.db import models

class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome

def extrair_id_youtube(url):
    """Devolve o ID de 11 caracteres de um link do YouTube, ou None se não for válido."""
    if not url:
        return None
    partes = urlparse(url)
    host = partes.netloc.lower().removeprefix('www.').removeprefix('m.')

    if host == 'youtu.be':
        video_id = partes.path.lstrip('/').split('/')[0]
    elif host in ('youtube.com', 'music.youtube.com'):
        if partes.path == '/watch':
            video_id = parse_qs(partes.query).get('v', [''])[0]
        elif partes.path.startswith(('/embed/', '/shorts/', '/live/')):
            video_id = partes.path.split('/')[2]
        else:
            return None
    else:
        return None

    return video_id if re.fullmatch(r'[\w-]{11}', video_id) else None

class Filme(models.Model):
    titulo = models.CharField(max_length=200)
    diretor = models.CharField(max_length=150, blank=True, default='')
    descricao = models.TextField() 
    ano_lancamento = models.IntegerField()
    duracao = models.IntegerField() # em minutos
    capa = models.ImageField(upload_to='capas_filmes/', blank=True, null=True)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='filmes',
    )
    
    trailer = models.URLField('Trailer (link do YouTube)', blank=True, null=True) # link do You Tube, opcional
    video = models.URLField('Filme (link do YouTube)', blank=True, null=True) 

    @property
    def video_embed_url(self):
        video_id = extrair_id_youtube(self.video)
        return f'https://www.youtube.com/embed/{video_id}' if video_id else None

    def __str__(self):
        return self.titulo