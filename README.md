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


## Tecnologias
- Python 3 e Django
- SQLite
- Pillow (upload de capas e fotos de perfil)
- HTML e CSS (Bootstrap-like próprio em `static/css/style.css`)

## Como rodar

Pré-requisito: Python 3 instalado.

```bash
git clone https://github.com/lenanelav/projetoppiM-V.git
cd projetoppiM-V

python -m venv venv
venv\Scripts\activate          # Windows  (Linux/macOS: source venv/bin/activate)

pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

O banco `db.sqlite3` não vem no repositório: ele é criado pelo `migrate`.
O `createsuperuser` cria a conta de administrador (você escolhe nome e senha).

## Contas de teste
- **Administrador:** a conta criada com `createsuperuser`, usada em `/admin/`.
- **Usuário comum:** crie pela tela `/pessoas/cadastro/`.

## Principais endereços
- `/`: catálogo de filmes (tela inicial)
- `/filmes/adicionar_filme/`: cadastrar filme
- `/pessoas/`: login · `/pessoas/cadastro/`: criar conta · `/pessoas/perfil/`: perfil
- `/admin/`: administração do Django

As imagens e vídeos enviados ficam na pasta `media/` (não versionada).

## Equipe
- Nome da dev A: Isabela Maia
- Nome da dev B: Valentina Marques