from django.urls import path
from . import views

app_name = 'filmes'

urlpatterns = [
    path('', views.listar_filmes, name='listar_filmes'),
    path('detalhes_filme/<int:filme_id>/', views.detalhes_filme, name='detalhes_filme'),
    path('assistir_filme/<int:filme_id>/', views.assistir_filme, name='assistir_filme'),
    path('adicionar_filme/', views.adicionar_filme, name='adicionar_filme'),
    path('editar_filme/<int:filme_id>/', views.editar_filme, name='editar_filme'),
]