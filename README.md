# AtlasPerf — Sistema de Monitoramento de Performance Multiesportiva

Trabalho de faculdade — Aplicação Web com Django e SQLite.

---

## Como rodar o projeto

### 1. Pré-requisitos
- Python 3.10+
- pip

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

### 3. Criar o banco de dados

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. (Opcional) Criar superusuário para o admin

```bash
python manage.py createsuperuser
```

### 5. Rodar o servidor

```bash
python manage.py runserver
```

### 6. Acessar no navegador

- Aplicação: http://localhost:8000
- Admin Django: http://localhost:8000/admin

---

## Funcionalidades

| Funcionalidade | Rota |
|---|---|
| Dashboard com gráficos | `/` |
| Lista de treinos | `/treinos/` |
| Novo treino | `/treinos/novo/` |
| Editar treino | `/treinos/<id>/editar/` |
| Detalhe do treino | `/treinos/<id>/` |
| Deletar treino | `/treinos/<id>/deletar/` |
| Histórico & relatórios | `/historico/` |

---

## Estrutura do Projeto

```
performance_app/
├── manage.py
├── requirements.txt
├── db.sqlite3              ← criado automaticamente
├── performance_app/        ← configurações Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── atleta/                 ← app principal
│   ├── models.py           ← Treino, Metrica
│   ├── views.py            ← toda a lógica
│   ├── forms.py            ← formulários
│   ├── urls.py             ← rotas
│   ├── admin.py            ← painel admin
│   └── templates/atleta/
│       ├── dashboard.html
│       ├── lista_treinos.html
│       ├── form_treino.html
│       ├── detalhe_treino.html
│       ├── historico.html
│       └── confirmar_delete.html
└── templates/
    └── base.html           ← layout base
```

---

## Requisitos atendidos

- ✅ Aplicação Web com design adaptável (responsivo)
- ✅ Todas as histórias leem e/ou escrevem no banco de dados
- ✅ Layout organizado com CSS, fontes e cores adequadas
- ✅ Persistência em banco de dados SQLite
- ✅ Framework Django (Python)
