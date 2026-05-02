from django.urls import path
from . import views

urlpatterns = [
    path('', views.tool_list, name='tool_list'),
    path('export/', views.tool_export_xls, name='tool_export_xls'),
    path('add/', views.tool_create, name='tool_create'),
    path('import/', views.tool_import, name='tool_import'),
    path('<int:pk>/edit/', views.tool_edit, name='tool_edit'),
    path('<int:pk>/delete/', views.tool_delete, name='tool_delete'),
]
