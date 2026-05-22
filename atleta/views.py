from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Sum, Avg, Count
from django.contrib import messages
from collections import defaultdict
import json

from .models import Treino, Metrica
from .forms import TreinoForm, MetricaFormSet


def dashboard(request):
    treinos = Treino.objects.all()
    total_treinos = treinos.count()
    total_minutos = treinos.aggregate(t=Sum('duracao_min'))['t'] or 0
    total_horas = round(total_minutos / 60, 1)

    # Minutos por esporte para gráfico de pizza
    por_esporte = (
        treinos.values('esporte')
        .annotate(total=Sum('duracao_min'))
        .order_by('-total')
    )

    esporte_labels = [e['esporte'].capitalize() for e in por_esporte]
    esporte_data = [e['total'] for e in por_esporte]

    # Treinos por mês (últimos 6 meses)
    from django.utils import timezone
    from datetime import timedelta

    hoje = timezone.now().date()
    seis_meses_atras = hoje - timedelta(days=180)
    treinos_recentes = treinos.filter(data__gte=seis_meses_atras).order_by('data')

    meses_dict = defaultdict(int)
    for t in treinos_recentes:
        chave = t.data.strftime('%b/%y')
        meses_dict[chave] += t.duracao_min

    meses_labels = list(meses_dict.keys())
    meses_data = list(meses_dict.values())

    # Distribuição de intensidade
    intensidade_qs = treinos.values('intensidade').annotate(total=Count('id'))
    intensidade_labels = [i['intensidade'].capitalize() for i in intensidade_qs]
    intensidade_data = [i['total'] for i in intensidade_qs]

    ultimos_treinos = treinos[:5]

    context = {
        'total_treinos': total_treinos,
        'total_horas': total_horas,
        'esportes_unicos': treinos.values('esporte').distinct().count(),
        'esporte_labels': json.dumps(esporte_labels),
        'esporte_data': json.dumps(esporte_data),
        'meses_labels': json.dumps(meses_labels),
        'meses_data': json.dumps(meses_data),
        'intensidade_labels': json.dumps(intensidade_labels),
        'intensidade_data': json.dumps(intensidade_data),
        'ultimos_treinos': ultimos_treinos,
    }
    return render(request, 'atleta/dashboard.html', context)


def lista_treinos(request):
    treinos = Treino.objects.all()
    esporte_filtro = request.GET.get('esporte', '')
    if esporte_filtro:
        treinos = treinos.filter(esporte=esporte_filtro)

    from .models import ESPORTES
    context = {
        'treinos': treinos,
        'esportes': ESPORTES,
        'esporte_filtro': esporte_filtro,
    }
    return render(request, 'atleta/lista_treinos.html', context)


def novo_treino(request):
    if request.method == 'POST':
        form = TreinoForm(request.POST)
        formset = MetricaFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            treino = form.save()
            formset.instance = treino
            formset.save()
            messages.success(request, 'Treino registrado com sucesso!')
            return redirect('dashboard')
    else:
        form = TreinoForm()
        formset = MetricaFormSet()

    return render(request, 'atleta/form_treino.html', {
        'form': form,
        'formset': formset,
        'titulo': 'Novo Treino',
        'acao': 'Registrar',
    })


def editar_treino(request, pk):
    treino = get_object_or_404(Treino, pk=pk)
    if request.method == 'POST':
        form = TreinoForm(request.POST, instance=treino)
        formset = MetricaFormSet(request.POST, instance=treino)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(request, 'Treino atualizado!')
            return redirect('lista_treinos')
    else:
        form = TreinoForm(instance=treino)
        formset = MetricaFormSet(instance=treino)

    return render(request, 'atleta/form_treino.html', {
        'form': form,
        'formset': formset,
        'titulo': 'Editar Treino',
        'acao': 'Salvar',
        'treino': treino,
    })


def detalhe_treino(request, pk):
    treino = get_object_or_404(Treino, pk=pk)
    metricas = treino.metricas.all()
    return render(request, 'atleta/detalhe_treino.html', {
        'treino': treino,
        'metricas': metricas,
    })


def deletar_treino(request, pk):
    treino = get_object_or_404(Treino, pk=pk)
    if request.method == 'POST':
        treino.delete()
        messages.success(request, 'Treino removido.')
        return redirect('lista_treinos')
    return render(request, 'atleta/confirmar_delete.html', {'treino': treino})


def historico(request):
    treinos = Treino.objects.all()

    # Métricas agrupadas por nome para evolução
    from django.db.models import F
    metricas = (
        Metrica.objects
        .select_related('treino')
        .order_by('nome', 'treino__data')
    )

    dados_metricas = defaultdict(list)
    for m in metricas:
        dados_metricas[m.nome].append({
            'data': m.treino.data.strftime('%d/%m/%y'),
            'valor': m.valor,
            'unidade': m.unidade,
        })

    # Stats gerais
    stats = {
        'total_treinos': treinos.count(),
        'total_horas': round((treinos.aggregate(t=Sum('duracao_min'))['t'] or 0) / 60, 1),
        'media_duracao': round(treinos.aggregate(a=Avg('duracao_min'))['a'] or 0),
        'esportes': treinos.values('esporte').distinct().count(),
    }

    context = {
        'stats': stats,
        'treinos': treinos,
        'dados_metricas': json.dumps(dict(dados_metricas)),
    }
    return render(request, 'atleta/historico.html', context)
