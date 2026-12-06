from django.contrib import admin
from .models import Categoria, ItemPedido, Pedido, Produto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
	list_display = ('nome', 'slug')
	search_fields = ('nome', 'slug')
	prepopulated_fields = {'slug': ('nome',)}


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
	list_display = ('nome', 'categoria', 'preco', 'disponivel', 'destaque')
	list_filter = ('categoria', 'disponivel', 'destaque')
	search_fields = ('nome', 'descricao', 'categoria__nome')


class ItemPedidoInline(admin.TabularInline):
	model = ItemPedido
	extra = 1


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
	list_display = (
		'id',
		'nome_cliente',
		'telefone',
		'tipo_entrega',
		'forma_pagamento',
		'status',
		'total',
		'criado_em',
	)
	list_filter = ('status', 'tipo_entrega', 'forma_pagamento', 'criado_em')
	search_fields = ('nome_cliente', 'telefone')
	inlines = (ItemPedidoInline,)
