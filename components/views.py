from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Count, F

from .models import Componente, SearchLog
from .forms import ComponenteForm


from django.http import HttpResponse
import csv

@login_required
def home_redirect(request):
    return redirect('components:componente_list')


@login_required
def componente_list(request):
    componentes = Componente.objects.all()
    return render(request, 'components/componente_list.html', {'componentes': componentes})


@login_required
def componente_create(request):
    if request.method == 'POST':
        form = ComponenteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('components:componente_list')
    else:
        form = ComponenteForm()
    return render(request, 'components/componente_form.html', {'form': form, 'title': 'Novo Componente'})


@login_required
def componente_update(request, pk):
    componente = get_object_or_404(Componente, pk=pk)
    if request.method == 'POST':
        form = ComponenteForm(request.POST, request.FILES, instance=componente)
        if form.is_valid():
            form.save()
            return redirect('components:componente_list')
    else:
        form = ComponenteForm(instance=componente)
    return render(request, 'components/componente_form.html', {'form': form, 'title': 'Editar Componente'})


@login_required
def componente_delete(request, pk):
    componente = get_object_or_404(Componente, pk=pk)
    if request.method == 'POST':
        componente.delete()
        return redirect('components:componente_list')
    return render(request, 'components/componente_confirm_delete.html', {'componente': componente})


@login_required
def componente_search(request):
    query = request.GET.get('q', '')
    resultados = Componente.objects.none()

    if query:
        resultados = Componente.objects.filter(
            Q(nome__icontains=query) |
            Q(descricao__icontains=query) |
            Q(localizacao__icontains=query)
        )

    return render(request, 'components/componente_search.html', {
        'query': query,
        'resultados': resultados
    })


@login_required
def componente_detail(request, pk):
    componente = get_object_or_404(Componente, pk=pk)

    Componente.objects.filter(pk=pk).update(
        total_buscas=F('total_buscas') + 1
    )

    componente.refresh_from_db()

    return render(request, 'components/componente_detail.html', {
        'componente': componente
    })


@login_required
def dashboard(request):
    mais_pesquisados = Componente.objects.order_by('-total_buscas')[:10]
    alertas = Componente.objects.filter(quantidade__lte=2)
    nunca_buscados = Componente.objects.filter(total_buscas=0)

    return render(request, 'components/dashboard.html', {
        'mais_pesquisados': mais_pesquisados,
        'alertas': alertas,
        'nunca_buscados': nunca_buscados,
    })

@login_required
def export_nunca_buscados_csv(request):
    componentes = Componente.objects.filter(total_buscas=0)

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="componentes_nunca_buscados.csv"'

    writer = csv.writer(response)
    writer.writerow(['Nome', 'Descrição', 'Quantidade', 'Localização'])

    for c in componentes:
        writer.writerow([c.nome, c.descricao, c.quantidade, c.localizacao])

    return response