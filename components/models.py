from django.db import models
from django.core.validators import FileExtensionValidator
from django.contrib.auth.decorators import login_required



class Componente(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    quantidade = models.PositiveIntegerField()
    imagem = models.ImageField(upload_to='componentes/imagens/', blank=True, null=True)
    localizacao = models.CharField(max_length=100, blank=True)
    total_buscas = models.PositiveIntegerField(default=0)

    datasheet = models.FileField(
        upload_to='componentes/datasheets/',
        blank=True,
        null=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['pdf', 'jpg', 'jpeg', 'png']
            )
        ]
    )

    def __str__(self):
        return self.nome


class SearchLog(models.Model):
    termo = models.CharField(max_length=255)
    criado_em = models.DateTimeField(auto_now_add=True)
    teve_resultado = models.BooleanField(default=True)

    def __str__(self):
        return self.termo
