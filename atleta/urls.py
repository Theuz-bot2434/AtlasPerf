from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('treinos/', views.lista_treinos, name='lista_treinos'),
    path('treinos/novo/', views.novo_treino, name='novo_treino'),
    path('treinos/<int:pk>/', views.detalhe_treino, name='detalhe_treino'),
    path('treinos/<int:pk>/editar/', views.editar_treino, name='editar_treino'),
    path('treinos/<int:pk>/deletar/', views.deletar_treino, name='deletar_treino'),
    path('historico/', views.historico, name='historico'),
]
