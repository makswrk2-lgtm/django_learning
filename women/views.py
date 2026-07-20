from django.http import HttpResponse, HttpResponseNotFound, Http404
from django.shortcuts import redirect, render
from django.urls import reverse
from django.template.loader import render_to_string

data_db = [
    {"name": "Maks", "age": 17, "is_published": True},
    {"name": "Yarema", "age": 19, "is_published": False},
    {"name": "Vitalik", "age": 23, "is_published": True},
]

posts = [
    {"id": 1, "title": "Python"},
    {"id": 2, "title": "Django"},
    {"id": 3, "title": "PostgreSQL"},
]

menu = [
    {"title": "Home page", "url_name": "home"},
    {"title": "About us", "url_name": "about"},
    {"title": "Contacts", "url_name": "contacts"},
]

data = {
    "data_db": data_db,
    "posts": posts,
    "menu": menu
}

cats_db = [
    {"id": 1, "name": "Maks"},
    {"id": 2, "name": "Yarema"},
    {"id": 3, "name": "Vitalik"},
]

def index(request):
    return render(request, "women/home_page.html", data)

def categories(request, cat_id):
    if cat_id == 1:
        return redirect('home')
    return HttpResponse(f"<h1>Categories titles</h1><p>Slug = {cat_id}</p>")

def about(request):
    return render(request, "women/about.html")

def contact(request):
    return HttpResponse("Contact page")

def even_num(request, num):
    return HttpResponse(f"<h1>Even number: {num}</h1>")

def hex_to_int(request, value_16):
    return HttpResponse(f"<h1>Int number: {value_16}</h1>")

def integer_to_hex(request, value_int):
    if value_int == 255:
        raise Http404
    return HttpResponse(f"<h1>Hex number: {value_int}</h1>")

def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Page not found</h1>")

def show_cat(request, cat_id):
    return index(request)