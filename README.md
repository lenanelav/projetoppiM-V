# projetoppiM&V

Estrutura dos arquivos
Projeto Django = locadora
Aplicativos (app) = filmes e pessoas

- *Login*: credenciamento
    - Informar nome e senha para ser direcionado ao seu perfil

O usuário comum deve ter acesso às seguintes telas:
- *Perfil*: usuario
    - Informações básicas de usário como nome, filmes assistidos e a lista de curtidas. 

- *Tela Inicial*: filmes listar 
    - Aqui, os principais filmes são exibidos em cartazes, o usuário pode interagir com eles clicando e passando o cursor. Além de acesso ao próprio perfil

- *Tela detalhes*: filme (id)
    - Nessa página, serão exibidas as informações que cabem ao ussuário. Como: gênero, ano, diretor, duração em minutos, cartaz, trailer (opcional), sinopse e o play.
    - É possível adicionar o filme à lista pessoal de curtidos.

- *Play*: filme assistir 
    - Nessa guia, terá apenas o vídeo sendo exposto.

O administrador terá acesso também a:
- *Criação*: filme adcionar
    - Lista os filmes existentes (apenas nome), abaixo do formulário de adição de filmes.
    - Será apresentado a um formulário onde devem ser inseridas todas as informações do filme:
        gênero:, ano, diretor, duração em minutos, cartaz, trailer (opcional), sinopse e o vídeo para o play.
- *Edição*: filme editar (id) - guia pop up
    - Página para correção de dados de algum filme já cadastrado.
- *Usuário*: usuario lista
    - Aqui ele pode vizualizar todos os usuários cadastrados


Perfis públicos:
nome: valentina
senha: lenanelav123

O projeto deve rodar dentro de um ambiente virtual com o django instalado.
