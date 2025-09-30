from django.urls import path
from .views import (
    TareaListView, TareaDetailView,
    TareaCreateView, TareaUpdateView, TareaDeleteView
)

urlpatterns = [
    path('', TareaListView.as_view(), name='tarea_list'),
    path('crear/', TareaCreateView.as_view(), name='tarea_create'),
    path('<int:pk>/', TareaDetailView.as_view(), name='tarea_detail'),
    path('<int:pk>/editar/', TareaUpdateView.as_view(), name='tarea_update'),
    path('<int:pk>/eliminar/', TareaDeleteView.as_view(), name='tarea_delete'),
]
