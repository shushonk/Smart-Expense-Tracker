from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('expenses/', views.expense_list, name='expense_list'),
    path('add/', views.add_expense, name='add_expense'),
    path('edit/<int:pk>/', views.edit_expense, name='edit_expense'),
    path('delete/<int:pk>/', views.delete_expense, name='delete_expense'),
    path('budget/', views.set_budget, name='set_budget'),
    path('monthly-summary/', views.monthly_summary, name='monthly_summary'),
    path('export/', views.export_csv, name='export_csv'),
]
