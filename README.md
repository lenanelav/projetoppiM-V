# projetoppiM&V

Locadora de filmes feita em Django, com visual inspirado no
[Tela Brasil](https://telabrasil.cultura.gov.br/) (fundo azul-marinho, destaques em amarelo e azul gov.br).

Estrutura dos arquivos
Projeto Django = locadora
Aplicativos (app) = filmes e pessoas

- *Login*: credenciamento
    - Informar nome e senha para ser direcionado ao seu perfil

O usuário comum deve ter acesso às seguintes telas:
- *Perfil*: usuario
    - Informações básicas do usuário, como nome, filmes assistidos e a lista de curtidas.

- *Tela Inicial*: filmes listar (`/`, que redireciona para `/filmes/`)
    - Aqui, os principais filmes são exibidos em cartazes (com a capa do filme, quando cadastrada). O usuário pode interagir com eles passando o cursor, e clicar em qualquer parte do card abre a tela de detalhes. Além de acesso ao próprio perfil

- *Tela detalhes*: filme (id)
    - Nessa página, serão exibidas as informações que cabem ao usuário. Como: gênero, ano, diretor, duração em minutos, cartaz, trailer (opcional), sinopse e o play.
    - É possível adicionar o filme à lista pessoal de curtidos.

- *Play*: filme assistir
    - Nessa guia, terá apenas o vídeo sendo exposto.

O administrador terá acesso também a:
- *Criação*: filme adicionar
    - Lista os filmes existentes (apenas nome), abaixo do formulário de adição de filmes.
    - Será apresentado a um formulário onde devem ser inseridas todas as informações do filme:
        gênero, ano, diretor, duração em minutos, cartaz (campo **capa**, upload de imagem), trailer (opcional), sinopse e o vídeo para o play.
- *Edição*: filme editar (id) - guia pop up
    - Página para correção de dados de algum filme já cadastrado (inclusive trocar a capa).
- *Usuário*: usuario lista
    - Aqui ele pode visualizar todos os usuários cadastrados


Perfis públicos:
nome: valentina
senha: lenanelav123

nome: P2Gerson
senha: maia@123

## Como rodar

O projeto deve rodar dentro de um ambiente virtual com as dependências do `requirements.txt` instaladas
(Django e Pillow; o Pillow é necessário para as fotos de perfil e as capas dos filmes).

```bash
python -m venv venv
venv\Scripts\activate          # Windows  (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Principais endereços:
- `http://127.0.0.1:8000/`: catálogo de filmes (tela inicial)
- `http://127.0.0.1:8000/filmes/adicionar_filme/`: cadastrar filme (com capa)
- `http://127.0.0.1:8000/pessoas/`: login · `/pessoas/cadastro/`: criar conta · `/pessoas/perfil/`: perfil
- `http://127.0.0.1:8000/admin/`: administração do Django

As imagens enviadas (capas e fotos de perfil) ficam na pasta `media/`.
