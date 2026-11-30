from django.urls import path
from . import views

urlpatterns = [
    path('', views.plant_list, name='plant_list'),
    path('add/', views.plant_create, name='plant_create'),
    path('edit/<str:pk>/', views.plant_update, name='plant_update'),
path('delete/<str:pk>/', views.plant_delete, name='plant_delete'),
path('detail/<str:pk>/',views.plant_detail,name='plant_detail'),
path('reports/', views.reports, name='reports'),
path('all/', views.plant_directory, name='plant_directory'),
]