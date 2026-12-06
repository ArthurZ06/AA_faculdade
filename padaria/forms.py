from django import forms

from .models import Pedido


class PedidoForm(forms.ModelForm):
	class Meta:
		model = Pedido
		fields = (
			'nome_cliente',
			'telefone',
			'tipo_entrega',
			'endereco',
			'horario_retirada',
			'forma_pagamento',
			'observacoes',
		)
		widgets = {
			'nome_cliente': forms.TextInput(attrs={'class': 'form-control'}),
			'telefone': forms.TextInput(attrs={'class': 'form-control'}),
			'tipo_entrega': forms.Select(attrs={'class': 'form-select'}),
			'endereco': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
			'horario_retirada': forms.TimeInput(
				attrs={'class': 'form-control', 'type': 'time'},
			),
			'forma_pagamento': forms.Select(attrs={'class': 'form-select'}),
			'observacoes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
		}