from django.shortcuts import render, redirect, get_object_or_404
from .models import Filme
from .forms import FilmeForm
from django.contrib.auth.decorators import login_required, user_passes_test
from pessoas.permissions import usuario_editor
from django.db.models import Count, Exists, OuterRef
from pessoas.models import Curtida


def listar_filmes(request):
    filmes = Filme.objects.all()
    filmes = Filme.objects.annotate(total_curtidas=Count('curtidas', distinct=True))

    if request.user.is_authenticated:
        filmes = filmes.annotate(
            curtido=Exists(
                Curtida.objects.filter(usuario=request.user, filme=OuterRef('pk'))
            )
        )
    return render(request, 'filmes/listar_filmes.html', {'filmes': filmes})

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
            # Redireciona usando o namespace 'filmes:listar_filmes'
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
            # Redireciona para os detalhes do filme usando filme_id
            return redirect('filmes:detalhes_filme', filme_id=filme.id)
    else:
        form = FilmeForm(instance=filme)
        
    return render(request, 'filmes/editar_filme.html', {'form': form, 'filme': filme})
