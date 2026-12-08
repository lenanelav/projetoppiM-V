from django.shortcuts import render, redirect 
from django.contrib.auth import login, logout 
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm 
from django.contrib.auth.decorators import login_required 
from django.contrib import messages 
from .models import Perfil
from .forms import UserRegisterForm, UserUpdateForm, PerfilForm

# Create your views here.

# Cadastrar usuario
def cadastrar_usuario(request):
    if request.method == 'POST': 
        form = UserRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Loga o usuário após o cadastro

            Perfil.objects.get_or_create(user=user)

            messages.success(request, 'Cadastro realizado com sucesso!')
            return redirect('pessoas:perfil_usuario')
    else:
        form = UserRegisterForm()

    return render(request, 'pessoas/cadastro.html', {'form': form})  

# Login do usuário
def login_usuario(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user) # Salva o ID do usuário na sessão do navegador
            messages.info(request, f'Bem-vindo, {user.username}!')
            return redirect('pessoas:perfil_usuario')
        else: 
            messages.error(request, 'Usuário ou senha inválidos.')

    else:
        form = AuthenticationForm()

    return render(request, 'pessoas/login.html', {'form': form})

# Sair da conta
@login_required
def logout_usuario(request):
    logout(request)
    messages.info(request, 'Você saiu da sua conta.')
    return redirect('pessoas:login')

# Exibir perfil do usuário
@login_required
def perfil_usuario(request):
    perfil, _ = Perfil.objects.get_or_create(user=request.user)

    return render(request, 'pessoas/perfil.html', {'usuario': request.user, 'perfil': perfil})

# Editar perfil do usuário
@login_required
def editar_perfil(request):
    perfil, _ = Perfil.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        perfil_form = PerfilForm(request.POST, request.FILES, instance=perfil)

        if user_form.is_valid() and perfil_form.is_valid():
            user_form.save()
            perfil_form.save()
            messages.success(request, 'Perfil atualizado com sucesso!')
            return redirect('pessoas:perfil_usuario')
    else:
        user_form = UserUpdateForm(instance=request.user)
        perfil_form = PerfilForm(instance=perfil)

    return render(request, 'pessoas/editar_perfil.html', {'user_form': user_form, 'perfil_form': perfil_form})