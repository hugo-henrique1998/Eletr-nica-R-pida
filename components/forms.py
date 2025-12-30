from django import forms
from django.core.exceptions import ValidationError
from .models import Componente


class ComponenteForm(forms.ModelForm):
    class Meta:
        model = Componente
        fields = [
            'nome',
            'descricao',
            'quantidade',
            'imagem',
            'localizacao',
            'datasheet'
        ]

        widgets = {
            'nome': forms.TextInput(attrs={
                'placeholder': 'Ex: Resistor 10kΩ'
            }),
            'descricao': forms.Textarea(attrs={
                'placeholder': 'Descrição do componente',
                'rows': 3
            }),
            'quantidade': forms.NumberInput(attrs={
                'placeholder': 'Quantidade em estoque',
                'min': 0
            }),
            'localizacao': forms.TextInput(attrs={
                'placeholder': 'Ex: Gaveta A3'
            }),
        }

        help_texts = {
            'nome': 'Nome identificador do componente.',
            'descricao': 'Informações adicionais ou observações.',
            'quantidade': 'Quantidade disponível em estoque.',
            'imagem': 'Imagem ilustrativa do componente.',
            'datasheet': 'Envie um PDF ou imagem com as especificações técnicas.',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Aplica Bootstrap em todos os campos
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')

        # Ajuste específico para uploads
        self.fields['imagem'].widget.attrs['class'] = 'form-control'
        self.fields['datasheet'].widget.attrs['class'] = 'form-control'

    def clean_datasheet(self):
        arquivo = self.cleaned_data.get('datasheet')

        # Se não enviou novo arquivo, mantém o atual
        if not arquivo:
            return arquivo

        content_type = getattr(arquivo, 'content_type', None)

        if content_type:
            if not (
                content_type == 'application/pdf' or
                content_type.startswith('image/')
            ):
                raise ValidationError(
                    'O datasheet deve ser um arquivo PDF ou uma imagem.'
                )

        return arquivo
