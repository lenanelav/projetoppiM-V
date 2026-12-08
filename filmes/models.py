from django.db import models

class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Filme(models.Model):
    titulo = models.CharField(max_length=200)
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


    def __str__(self):
        return self.titulo