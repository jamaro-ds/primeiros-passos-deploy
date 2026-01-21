from django.urls import path
from . import views

# O app_name é o que permite usares {% url 'unidades:list' %} no HTML
app_name = 'unidades'

urlpatterns = [
    # Rota para a lista de unidades
    path('', views.UnidadeListView.as_view(), name='list'),
    
    # Rota para o formulário de criação (Novo)
    path('novo/', views.UnidadeCreateView.as_view(), name='create'),
    
    # Rota para editar (precisa do ID/PK)
    path('editar/<int:pk>/', views.UnidadeUpdateView.as_view(), name='update'),
    
    # Rota para excluir (precisa do ID/PK)
    path('excluir/<int:pk>/', views.UnidadeDeleteView.as_view(), name='delete'),
]