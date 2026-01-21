from django.urls import path
from . import views

app_name = 'salas'

urlpatterns = [
    path('', views.SalaListView.as_view(), name='list'),
    path('novo/', views.SalaCreateView.as_view(), name='create'),
    path('editar/<int:pk>/', views.SalaUpdateView.as_view(), name='update'),
    path('excluir/<int:pk>/', views.SalaDeleteView.as_view(), name='delete'),
]