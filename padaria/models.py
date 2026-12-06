from django.db import models


class Categoria(models.Model):
	nome = models.CharField(max_length=100)
	slug = models.SlugField(max_length=100, unique=True)

	class Meta:
		verbose_name = 'categoria'
		verbose_name_plural = 'categorias'

	def __str__(self):
		return self.nome


class Produto(models.Model):
	nome = models.CharField(max_length=150)
	categoria = models.ForeignKey(
		Categoria,
		on_delete=models.CASCADE,
		related_name='produtos',
	)
	descricao = models.TextField()
	preco = models.DecimalField(max_digits=10, decimal_places=2)
	imagem = models.ImageField(upload_to='produtos/', blank=True)
	disponivel = models.BooleanField(default=True)
	destaque = models.BooleanField(default=False)

	class Meta:
		verbose_name = 'produto'
		verbose_name_plural = 'produtos'

	def __str__(self):
		return self.nome


class Pedido(models.Model):
	class TipoEntrega(models.TextChoices):
		RETIRADA = 'retirada', 'Retirada Expressa'
		ENTREGA = 'entrega', 'Entrega'

	class FormaPagamento(models.TextChoices):
		PIX = 'pix', 'Pix'
		CARTAO = 'cartao', 'Cartão'
		DINHEIRO = 'dinheiro', 'Dinheiro'

	class Status(models.TextChoices):
		PENDENTE = 'pendente', 'Pendente'
		EM_PREPARO = 'em_preparo', 'Em Preparo'
		PRONTO = 'pronto', 'Pronto'
		ENTREGUE = 'entregue', 'Entregue'

	nome_cliente = models.CharField(max_length=150)
	telefone = models.CharField(max_length=20)
	tipo_entrega = models.CharField(max_length=20, choices=TipoEntrega.choices)
	endereco = models.TextField(blank=True)
	horario_retirada = models.TimeField(blank=True, null=True)
	forma_pagamento = models.CharField(max_length=20, choices=FormaPagamento.choices)
	observacoes = models.TextField(blank=True)
	status = models.CharField(
		max_length=20,
		choices=Status.choices,
		default=Status.PENDENTE,
	)
	criado_em = models.DateTimeField(auto_now_add=True)
	total = models.DecimalField(max_digits=10, decimal_places=2, default=0)

	class Meta:
		verbose_name = 'pedido'
		verbose_name_plural = 'pedidos'

	def __str__(self):
		return f'Pedido #{self.pk} - {self.nome_cliente}'


class ItemPedido(models.Model):
	pedido = models.ForeignKey(
		Pedido,
		on_delete=models.CASCADE,
		related_name='itens',
	)
	produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
	quantidade = models.PositiveIntegerField()
	preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)

	class Meta:
		verbose_name = 'item do pedido'
		verbose_name_plural = 'itens do pedido'

	def __str__(self):
		return f'{self.quantidade} x {self.produto.nome}'
