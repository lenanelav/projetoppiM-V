from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404

from pessoas.permissions import usuario_editor
from .forms import FilmeForm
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

    filmes = Filme.objects.select_related('categoria')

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

    return render(request, 'filmes/listar_filmes.html', {
        'filmes': page_obj,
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
    return render(request, 'filmes/detalhes_filme.html', {'filme': filme})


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
