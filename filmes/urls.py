from django.urls import path
from . import views

app_name = 'filmes'

urlpatterns = [
    path('', views.listar_filmes, name='listar_filmes'),
    path('detalhes_filme/<int:filme_id>/', views.detalhes_filme, name='detalhes_filme'),
    path('assistir_filme/<int:filme_id>/', views.assistir_filme, name='assistir_filme'),
    path('adicionar_filme/', views.adicionar_filme, name='adicionar_filme'),
    path('editar_filme/<int:filme_id>/', views.editar_filme, name='editar_filme'),
    path('excluir_filme/<int:filme_id>/', views.excluir_filme, name='excluir_filme'),
    path('categorias/', views.listar_categorias, name='listar_categorias'),
    path('categorias/adicionar/', views.adicionar_categoria, name='adicionar_categoria'),
    path('categorias/<int:categoria_id>/editar/', views.editar_categoria, name='editar_categoria'),
    path('categorias/<int:categoria_id>/excluir/', views.excluir_categoria, name='excluir_categoria'),
]