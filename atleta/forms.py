from django import forms
from .models import Treino, Metrica


class TreinoForm(forms.ModelForm):
    class Meta:
        model = Treino
        fields = ['data', 'esporte', 'duracao_min', 'intensidade', 'observacoes']
        widgets = {
            'data': forms.DateInput(attrs={'type': 'date', 'class': 'form-input'}),
            'esporte': forms.Select(attrs={'class': 'form-input'}),
            'duracao_min': forms.NumberInput(attrs={'class': 'form-input', 'min': 1}),
            'intensidade': forms.Select(attrs={'class': 'form-input'}),
            'observacoes': forms.Textarea(attrs={'class': 'form-input', 'rows': 3}),
        }


class MetricaForm(forms.ModelForm):
    class Meta:
        model = Metrica
        fields = ['nome', 'valor', 'unidade']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Ex: Distância'}),
            'valor': forms.NumberInput(attrs={'class': 'form-input', 'step': '0.01'}),
            'unidade': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Ex: km'}),
        }


MetricaFormSet = forms.inlineformset_factory(
    Treino, Metrica,
    form=MetricaForm,
    extra=3,
    can_delete=True,
)
