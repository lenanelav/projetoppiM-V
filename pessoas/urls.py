from django.urls import path
from . import views

app_name = 'pessoas'

urlpatterns = [
    path('', views.login_usuario, name='login'),
    path('cadastro/', views.cadastrar_usuario, name='cadastro'),
    path('logout/', views.logout_usuario, name='logout'),
    path('perfil/', views.perfil_usuario, name='perfil_usuario'),
    path('perfil/editar/', views.editar_perfil, name='editar_perfil'),
    path('curtir/<int:filme_id>/', views.alternar_curtida, name='alternar_curtida'),
    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
]
