
from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_page, name='main'),  # Главная
    path('news/', views.news, name='news'),  # Новости города
    path('management/', views.management, name='management'),  # Руководство города
    path('facts/', views.facts, name='facts'),  # Факты о городе
    path('services/', views.city_services, name='services'),  # Контакты служб
]
