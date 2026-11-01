from django.shortcuts import render
from django.shortcuts import render, redirect 
from django.contrib.auth import login, logout, authenticate 
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm 
from django.contrib.auth.decorators import login_required 
from django.contrib import messages 
from .models import Perfil

# Create your views here.

# Cadastrar usuario
def cadastrar_usuario(request):
    if request.method == 'POST': 
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            Perfil.objects.get_or_create(user=user)

            messages.success(request, 'Cadastro realizado com sucesso! Faça login para continuar.')
            return redirect('login')
        
    else:
        form = UserCreationForm()

    return render(request, 'pessoas/cadastro.html', {'form': form})  

# Login do usuário
def login_usuario(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                messages.info(request, f'Bem-vindo de volta, {username}!')
                return redirect('home')  # Redireciona para a página inicial após o login
            
            else:
                messages.error(request, 'Usuário ou senha inválidos.')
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

    contexto = {
        'usuario': request.user, 
        'perfil': perfil,
    }
    
    return render(request, 'pessoas/perfil.html', contexto)