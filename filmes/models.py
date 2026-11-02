from django.db import models

class Filme(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField() 
    ano_lancamento = models.IntegerField()
    duracao = models.IntegerField() # em minutos

    def __str__(self):
        return self.titulo