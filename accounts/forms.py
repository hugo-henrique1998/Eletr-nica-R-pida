from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class BootstrapFormMixin:
    """
    Aplica Bootstrap aos campos:
    - class="form-control"
    - placeholder automático baseado no label
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': field.label
            })


class UserCreateForm(BootstrapFormMixin, UserCreationForm):
    email = forms.EmailField(
        required=True,
        help_text='Informe um e-mail válido.'
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'first_name',
            'last_name',
            'password1',
            'password2'
        ]

        help_texts = {
            'username': 'Obrigatório. Até 150 caracteres.',
            'password1': 'Mínimo de 8 caracteres.',
            'password2': 'Repita a senha para confirmação.',
        }


class UserUpdateForm(BootstrapFormMixin, forms.ModelForm):
    email = forms.EmailField(
        required=True,
        help_text='Informe um e-mail válido.'
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'first_name',
            'last_name'
        ]


class CustomLoginForm(BootstrapFormMixin, AuthenticationForm):
    pass
