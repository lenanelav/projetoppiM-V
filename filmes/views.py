from django.shortcuts import render

# Create your views here.
def listar_filmes(request):
    # Lógica para listar os filmes
    return render(request, 'filmes/listar_filmes.html')

def detalhes_filme(request, filme_id):
    # Lógica para exibir os detalhes de um filme específico
    return render(request, 'filmes/detalhes_filme.html', {'filme_id': filme_id})

def assistir_filme(request, filme_id):
    # Lógica para assistir a um filme específico
    return render(request, 'filmes/assistir_filme.html', {'filme_id': filme_id})

def adicionar_filme(request):
    # Lógica para adicionar um novo filme
    return render(request, 'filmes/adicionar_filme.html')

def editar_filme(request, filme_id):
    # Lógica para editar um filme específico
    return render(request, 'filmes/editar_filme.html', {'filme_id': filme_id})