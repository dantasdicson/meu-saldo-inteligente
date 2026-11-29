from django.urls import path

from . import views

app_name = 'caixa'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('trilhas/', views.learning_trails, name='trilhas'),
    path(
        'apresentacao/concluir/',
        views.complete_onboarding,
        name='complete_onboarding',
    ),
    path(
        'reserva-emergencia/orientacao/concluir/',
        views.complete_reserve_intro,
        name='complete_reserve_intro',
    ),
    path('glossario/', views.market_glossary, name='market_glossary'),
    path(
        'calculadora-renda/',
        views.retirement_income_calculator,
        name='retirement_calculator',
    ),
    path('api/cotacoes/', views.market_summary, name='market_summary'),
    path('cadastro/', views.register, name='register'),
    path('conta/perfil/', views.edit_profile, name='edit_profile'),
]
