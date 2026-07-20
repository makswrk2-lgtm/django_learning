from django.urls import path, include, register_converter
from . import views
from .converters import EvenIntConverter, HexConverter, IntegerConverter

register_converter(EvenIntConverter, 'even')
register_converter(HexConverter, 'from_hex')
register_converter(IntegerConverter, "from_integer")

urlpatterns = [
    path('', views.index, name='home'),
    path('cats/<str:cat_id>/', views.categories,), # http://127.0.0.1:8000/women/cats/ef-wefwe-E-FEL_FL2fi/
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contacts'),
    path('<even:num>/', views.even_num),
    path('<from_hex:value_16>/', views.hex_to_int),
    path('<from_integer:value_int>/', views.integer_to_hex),
    path('categories/<int:cat_id>/', views.show_cat, name='show_cat'),
]