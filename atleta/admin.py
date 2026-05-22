from django.contrib import admin
from .models import Treino, Metrica


class MetricaInline(admin.TabularInline):
    model = Metrica
    extra = 1


@admin.register(Treino)
class TreinoAdmin(admin.ModelAdmin):
    list_display = ['data', 'esporte', 'duracao_min', 'intensidade']
    list_filter = ['esporte', 'intensidade']
    inlines = [MetricaInline]


@admin.register(Metrica)
class MetricaAdmin(admin.ModelAdmin):
    list_display = ['treino', 'nome', 'valor', 'unidade']
