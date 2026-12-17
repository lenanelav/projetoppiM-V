from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from django.contrib import messages
from django.db.models import Count
from pessoas.models import Curtida
from pessoas.permissions import usuario_editor
from .forms import FilmeForm, CategoriaForm
from .models import Filme, Categoria

ORDENACOES = {
    'recentes': ('-id',),
    'titulo': ('titulo',),
    'ano': ('-ano_lancamento', 'titulo'),
}


def listar_filmes(request):
    busca = request.GET.get('busca', '').strip()
    categoria_id = request.GET.get('categoria', '')
    ordem = request.GET.get('ordem', 'recentes')
    if ordem not in ORDENACOES:
        ordem = 'recentes'

    filmes = Filme.objects.select_related('categoria').annotate(
        total_curtidas=Count('curtidas')
    )

    if busca:
        filmes = filmes.filter(titulo__icontains=busca)
    if categoria_id.isdigit():
        filmes = filmes.filter(categoria_id=categoria_id)

    filmes = filmes.order_by(*ORDENACOES[ordem])

    paginator = Paginator(filmes, 8)
    page_obj = paginator.get_page(request.GET.get('page'))

    # parâmetros atuais sem "page", para os links da paginação
    parametros = request.GET.copy()
    parametros.pop('page', None)

    # Marca quais filmes da página o usuário logado já curtiu
    filmes_pagina = list(page_obj)
    ids_curtidos = set()
    if request.user.is_authenticated:
        ids_curtidos = set(
            Curtida.objects.filter(usuario=request.user, filme__in=filmes_pagina)
            .values_list('filme_id', flat=True)
        )
    for filme in filmes_pagina:
        filme.curtido = filme.id in ids_curtidos

    return render(request, 'filmes/listar_filmes.html', {
        'filmes': filmes_pagina,
        'page_obj': page_obj,
        'categorias': Categoria.objects.all(),
        'busca': busca,
        'categoria_selecionada': categoria_id,
        'ordem': ordem,
        'querystring': parametros.urlencode(),
    })


def detalhes_filme(request, filme_id):
    filme = get_object_or_404(Filme, id=filme_id)
    total_curtidas = filme.curtidas.count()
    curtido = (
        request.user.is_authenticated
        and filme.curtidas.filter(usuario=request.user).exists()
    )
    return render(request, 'filmes/detalhes_filme.html', {
        'filme': filme,
        'curtido': curtido,
        'total_curtidas': total_curtidas,
    })


def assistir_filme(request, filme_id):
    filme = get_object_or_404(Filme, id=filme_id)
    return render(request, 'filmes/assistir_filme.html', {'filme': filme})


@login_required
@user_passes_test(usuario_editor)
def adicionar_filme(request):
    if request.method == 'POST':
        form = FilmeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('filmes:listar_filmes')
    else:
        form = FilmeForm()

    return render(request, 'filmes/adicionar_filme.html', {'form': form})


@login_required
@user_passes_test(usuario_editor)
def editar_filme(request, filme_id):
    filme = get_object_or_404(Filme, id=filme_id)
    if request.method == 'POST':
        form = FilmeForm(request.POST, request.FILES, instance=filme)
        if form.is_valid():
            form.save()
            return redirect('filmes:detalhes_filme', filme_id=filme.id)
    else:
        form = FilmeForm(instance=filme)

    return render(request, 'filmes/editar_filme.html', {'form': form, 'filme': filme})

@login_required
@user_passes_test(usuario_editor)
def listar_categorias(request):
    categorias = Categoria.objects.annotate(total_filmes=Count('filmes'))
    return render(request, 'filmes/listar_categorias.html', {'categorias': categorias})


@login_required
@user_passes_test(usuario_editor)
def adicionar_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria criada com sucesso!')
            return redirect('filmes:listar_categorias')
    else:
        form = CategoriaForm()

    return render(request, 'filmes/form_categoria.html',
                  {'form': form, 'titulo': 'Nova categoria'})


@login_required
@user_passes_test(usuario_editor)
def editar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoria atualizada com sucesso!')
            return redirect('filmes:listar_categorias')
    else:
        form = CategoriaForm(instance=categoria)

    return render(request, 'filmes/form_categoria.html',
                  {'form': form, 'titulo': 'Editar categoria'})


@login_required
@user_passes_test(usuario_editor)
def excluir_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == 'POST':
        nome = categoria.nome
        categoria.delete()
        messages.success(request, f'Categoria "{nome}" excluída.')
        return redirect('filmes:listar_categorias')

    return render(request, 'filmes/excluir_categoria.html', {
        'categoria': categoria,
        'total_filmes': categoria.filmes.count(),
    })

@login_required
@user_passes_test(usuario_editor)
def excluir_filme(request, filme_id):
    filme = get_object_or_404(Filme, id=filme_id)
    if request.method == 'POST':
        titulo = filme.titulo
        filme.delete()
        messages.success(request, f'Filme "{titulo}" excluído.')
        return redirect('filmes:listar_filmes')

    return render(request, 'filmes/excluir_filme.html', {'filme': filme})