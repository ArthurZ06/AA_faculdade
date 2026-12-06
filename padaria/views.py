from decimal import Decimal

from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import PedidoForm
from .models import Categoria, ItemPedido, Pedido, Produto


def home(request):
	categorias = Categoria.objects.all()
	produtos = Produto.objects.select_related('categoria').all()
	categoria_slug = request.GET.get('categoria')

	if categoria_slug:
		produtos = produtos.filter(categoria__slug=categoria_slug)

	context = {
		'categorias': categorias,
		'produtos_destaque': Produto.objects.filter(
			destaque=True,
			disponivel=True,
		).select_related('categoria'),
		'produtos': produtos,
		'categoria_selecionada': categoria_slug,
	}
	return render(request, 'padaria/home.html', context)


def detalhe_produto(request, produto_id):
	produto = get_object_or_404(
		Produto.objects.select_related('categoria'),
		pk=produto_id,
	)
	return render(request, 'padaria/detalhe_produto.html', {'produto': produto})


def _montar_itens_carrinho(carrinho):
	produtos = Produto.objects.filter(pk__in=carrinho.keys()).select_related('categoria')
	itens = []
	total = Decimal('0.00')

	for produto in produtos:
		try:
			quantidade = int(carrinho.get(str(produto.pk), 0))
		except (TypeError, ValueError):
			continue

		if quantidade <= 0:
			continue

		subtotal = produto.preco * quantidade
		itens.append({
			'produto': produto,
			'quantidade': quantidade,
			'subtotal': subtotal,
		})
		total += subtotal

	return itens, total


@require_POST
def adicionar_ao_carrinho(request, produto_id):
	produto = get_object_or_404(Produto, pk=produto_id)
	if not produto.disponivel:
		messages.error(request, 'Este produto está esgotado e não pode ser adicionado.')
		return redirect('home')

	try:
		quantidade = int(request.POST.get('quantidade', 1))
	except (TypeError, ValueError):
		quantidade = 1

	if quantidade < 1:
		messages.error(request, 'Informe uma quantidade maior que zero.')
		return redirect('detalhe_produto', produto_id=produto.pk)

	carrinho = request.session.get('carrinho', {})
	chave_produto = str(produto.pk)
	try:
		quantidade_atual = int(carrinho.get(chave_produto, 0))
	except (TypeError, ValueError):
		quantidade_atual = 0

	carrinho[chave_produto] = quantidade_atual + quantidade
	request.session['carrinho'] = carrinho
	messages.success(request, f'{produto.nome} foi adicionado ao carrinho.')
	return redirect('ver_carrinho')


def ver_carrinho(request):
	carrinho = request.session.get('carrinho', {})
	itens_carrinho, total = _montar_itens_carrinho(carrinho)
	return render(request, 'padaria/carrinho.html', {
		'itens_carrinho': itens_carrinho,
		'total': total,
	})


@require_POST
def atualizar_carrinho(request, produto_id):
	carrinho = request.session.get('carrinho', {})
	chave_produto = str(produto_id)

	if chave_produto in carrinho:
		try:
			quantidade = int(request.POST.get('quantidade', 0))
		except (TypeError, ValueError):
			messages.error(request, 'Informe uma quantidade válida.')
			return redirect('ver_carrinho')

		if quantidade <= 0:
			carrinho.pop(chave_produto, None)
		else:
			carrinho[chave_produto] = quantidade
		request.session['carrinho'] = carrinho

	return redirect('ver_carrinho')


@require_POST
def remover_do_carrinho(request, produto_id):
	carrinho = request.session.get('carrinho', {})
	carrinho.pop(str(produto_id), None)
	request.session['carrinho'] = carrinho
	return redirect('ver_carrinho')


def checkout(request):
	carrinho = request.session.get('carrinho', {})
	itens_carrinho, total = _montar_itens_carrinho(carrinho)
	if not itens_carrinho:
		messages.warning(request, 'Seu carrinho está vazio.')
		return redirect('home')

	if request.method == 'POST':
		form = PedidoForm(request.POST)
		if form.is_valid():
			indisponiveis = [
				item['produto'].nome
				for item in itens_carrinho
				if not item['produto'].disponivel
			]
			if indisponiveis:
				messages.error(
					request,
					'Indisponível no momento: ' + ', '.join(indisponiveis) + '.',
				)
				return redirect('ver_carrinho')

			with transaction.atomic():
				pedido = form.save(commit=False)
				pedido.total = total
				pedido.save()
				ItemPedido.objects.bulk_create([
					ItemPedido(
						pedido=pedido,
						produto=item['produto'],
						quantidade=item['quantidade'],
						preco_unitario=item['produto'].preco,
					)
					for item in itens_carrinho
				])

			request.session['carrinho'] = {}
			return redirect('confirmacao_pedido', pedido_id=pedido.pk)
	else:
		form = PedidoForm()

	return render(request, 'padaria/checkout.html', {
		'form': form,
		'itens_carrinho': itens_carrinho,
		'total': total,
	})


def confirmacao_pedido(request, pedido_id):
	pedido = get_object_or_404(
		Pedido.objects.prefetch_related('itens__produto'),
		pk=pedido_id,
	)
	itens_pedido = [
		{
			'item': item,
			'subtotal': item.preco_unitario * item.quantidade,
		}
		for item in pedido.itens.all()
	]
	return render(request, 'padaria/confirmacao_pedido.html', {
		'pedido': pedido,
		'itens_pedido': itens_pedido,
	})
