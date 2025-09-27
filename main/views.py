from django.shortcuts import render


from django.http import HttpResponse

def main_page(request):
    return HttpResponse("<h1>Главная</h1><p>Добро пожаловать в наш город!</p>")

def news(request):
    return HttpResponse("<h1>Новости города</h1><p>Последние новости...</p>")

def management(request):
    return HttpResponse("<h1>Руководство города</h1><p>Информация о руководстве...</p>")

def facts(request):
    return HttpResponse("<h1>Факты о городе</h1><p>Интересные факты...</p>")

def city_services(request):
    return HttpResponse("<h1>Контактные телефоны городских служб</h1><p>Телефоны служб...</p>")

