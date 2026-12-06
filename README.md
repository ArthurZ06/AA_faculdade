# Padaria da Maria

Sistema web de vitrine e encomendas para uma padaria, desenvolvido como projeto acadêmico com Python e Django.

## Problema e objetivo

A padaria da diretora Maria enfrenta filas longas e clientes que precisam se deslocar até o estabelecimento apenas para consultar produtos ou fazer uma compra. O sistema apresenta os produtos e sua disponibilidade online, destaca pães e fornadas do dia e permite que o cliente monte um carrinho, escolha retirada ou entrega e envie uma encomenda.

## Tecnologias

- Python 3 e Django
- SQLite, banco de dados padrão do Django
- HTML5 e CSS3
- Bootstrap 5 e Bootstrap Icons via CDN
- Pillow para suporte a imagens de produtos
- Git e GitHub para controle de versão e hospedagem do repositório

## Funcionalidades

- Vitrine de produtos com filtro por categoria.
- Destaque de pães e outros produtos selecionados pela padaria.
- Exibição de produtos esgotados, sem permitir sua inclusão no carrinho.
- Página de detalhes de cada produto.
- Carrinho mantido na sessão do Django, com alteração de quantidades e remoção de itens.
- Checkout com dados do cliente, retirada ou entrega e forma de pagamento.
- Confirmação do pedido com número, itens e total.
- Painel Django Admin para gerenciar categorias, produtos, pedidos e itens.

## Organização do projeto

```text
setup/       Configurações e URLs principais do Django
padaria/     Modelos, formulários, views, rotas e templates do app
media/       Imagens enviadas para produtos (armazenamento local)
manage.py    Utilitário de administração do Django
```

O projeto segue a arquitetura MTV do Django: os modelos representam os dados, as views processam as requisições e selecionam as respostas, e os templates apresentam as páginas HTML.

## Executar localmente no Linux

### 1. Clonar o repositório

Substitua a URL de exemplo pela URL HTTPS do repositório no GitHub:

```bash
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
cd SEU_REPOSITORIO
```

### 2. Criar e ativar o ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

O arquivo `requirements.txt` deve estar no repositório:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Preparar o banco de dados

```bash
python manage.py migrate
python manage.py createsuperuser
```

Siga as perguntas do terminal para criar o usuário administrador.

### 5. Iniciar o servidor

```bash
python manage.py runserver
```

Abra `http://127.0.0.1:8000/` para acessar a vitrine e `http://127.0.0.1:8000/admin/` para entrar no painel administrativo.

## Gerar o arquivo de dependências

Com o ambiente virtual do projeto ativado, gere ou atualize `requirements.txt` na raiz:

```bash
python -m pip freeze > requirements.txt
```

## Observações sobre os dados locais

O arquivo SQLite (`db.sqlite3`) e os arquivos enviados para `media/` não são incluídos no Git. Ao clonar o repositório, as migrações criam um banco novo; crie um superusuário e cadastre novamente as categorias e os produtos pelo admin. As imagens locais também precisam ser adicionadas novamente.