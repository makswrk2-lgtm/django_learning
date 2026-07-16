from django.urls import path
from . import views

urlpatterns = [
    path('news/', views.index, name='news_home'),
    path('article/<int:id>', views.articles, name='article')
]