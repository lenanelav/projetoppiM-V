from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST
from .models import Perfil
from .forms import UserRegisterForm, UserUpdateForm, PerfilForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404
from django.utils.http import url_has_allowed_host_and_scheme
from filmes.models import Filme
from .models import Perfil, Curtida
from .permissions import usuario_editor


# Cadastrar usuario
def cadastrar_usuario(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Loga o usuário após o cadastro

            Perfil.objects.get_or_create(user=user)

            messages.success(request, 'Cadastro realizado com sucesso! Você já está logado.')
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
            login(request, user)  # Salva o ID do usuário na sessão do navegador
            messages.info(request, f'Bem-vindo, {user.username}!')

            # Volta para a página que o usuário tentou acessar (?next=)
            next_url = request.GET.get('next') or request.POST.get('next')
            if next_url and url_has_allowed_host_and_scheme(
                next_url, allowed_hosts={request.get_host()}
            ):
                return redirect(next_url)
            return redirect(settings.LOGIN_REDIRECT_URL)
        else:
            messages.error(request, 'Usuário ou senha inválidos.')

    else:
        form = AuthenticationForm()

    return render(request, 'pessoas/login.html', {'form': form})


# Sair da conta (somente POST, sem @login_required)
@require_POST
def logout_usuario(request):
    logout(request)
    messages.info(request, 'Você saiu da sua conta.')
    return redirect(settings.LOGOUT_REDIRECT_URL)


# Exibir perfil do usuário
@login_required
def perfil_usuario(request):
    perfil, _ = Perfil.objects.get_or_create(user=request.user)

    curtidas = (
        Curtida.objects.filter(usuario=request.user)
        .select_related('filme')
    )
    paginator = Paginator(curtidas, 6)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'pessoas/perfil.html', {
        'usuario': request.user,
        'perfil': perfil,
        'page_obj': page_obj,
        'total_curtidas': paginator.count,
    })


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

@login_required
@require_POST
def alternar_curtida(request, filme_id):
    filme = get_object_or_404(Filme, pk=filme_id)
    curtida, criada = Curtida.objects.get_or_create(usuario=request.user, filme=filme)

    if criada:
        messages.success(request, f'Você curtiu "{filme.titulo}".')
    else:
        curtida.delete()
        messages.info(request, f'Você removeu a curtida de "{filme.titulo}".')

    # Volta para a página de origem (com busca, categoria e página preservadas)
    next_url = request.POST.get('next')
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        return redirect(next_url)
    return redirect('filmes:detalhes_filme', filme.pk)

# Lista de usuários (somente editores / administrador)
@login_required
@user_passes_test(usuario_editor)
def lista_usuarios(request):
    usuarios = User.objects.prefetch_related('groups').order_by('username')
    page_obj = Paginator(usuarios, 10).get_page(request.GET.get('page'))

    return render(request, 'pessoas/lista_usuarios.html', {
        'usuarios': page_obj,
        'page_obj': page_obj,
    })