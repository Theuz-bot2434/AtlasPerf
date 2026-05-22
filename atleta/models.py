from django.db import models


ESPORTES = [
    ('corrida', 'Corrida'),
    ('natacao', 'Natação'),
    ('ciclismo', 'Ciclismo'),
    ('musculacao', 'Musculação'),
    ('futebol', 'Futebol'),
    ('basquete', 'Basquete'),
    ('tenis', 'Tênis'),
    ('outro', 'Outro'),
]

INTENSIDADE = [
    ('leve', 'Leve'),
    ('moderada', 'Moderada'),
    ('intensa', 'Intensa'),
    ('maxima', 'Máxima'),
]


class Treino(models.Model):
    data = models.DateField(verbose_name='Data')
    esporte = models.CharField(max_length=20, choices=ESPORTES, verbose_name='Esporte')
    duracao_min = models.PositiveIntegerField(verbose_name='Duração (min)')
    intensidade = models.CharField(max_length=10, choices=INTENSIDADE, verbose_name='Intensidade')
    observacoes = models.TextField(blank=True, verbose_name='Observações')
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data', '-criado_em']
        verbose_name = 'Treino'
        verbose_name_plural = 'Treinos'

    def __str__(self):
        return f"{self.get_esporte_display()} — {self.data}"


class Metrica(models.Model):
    treino = models.ForeignKey(Treino, on_delete=models.CASCADE, related_name='metricas')
    nome = models.CharField(max_length=50, verbose_name='Métrica')
    valor = models.FloatField(verbose_name='Valor')
    unidade = models.CharField(max_length=20, verbose_name='Unidade (ex: km, kg, min)')

    class Meta:
        verbose_name = 'Métrica'
        verbose_name_plural = 'Métricas'

    def __str__(self):
        return f"{self.nome}: {self.valor} {self.unidade}"
