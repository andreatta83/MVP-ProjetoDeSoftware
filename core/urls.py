from django.urls import path
from . import views

urlpatterns = [
    path('beneficiarios/', views.lista_beneficiarios, name='lista_beneficiarios'),
    path('solicitacoes/', views.lista_solicitacoes, name='lista_solicitacoes'),
    path('solicitacoes/<int:pk>/status/', views.atualizar_status_solicitacao, name='atualizar_status_solicitacao'),
]
