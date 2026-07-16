from django.http import HttpResponse, HttpResponseNotFound, Http404
from django.shortcuts import redirect

def index(request):
    return HttpResponse("women app page.")

def categories(request, cat_id):
    if cat_id == 1:
        return redirect('home')
    return HttpResponse(f"<h1>Categories titles</h1><p>Slug = {cat_id}</p>")

def about(request):
    return HttpResponse("About page")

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