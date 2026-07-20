from django import template
from women import views

register = template.Library()

@register.simple_tag(name="get_cats")
def get_categories():
    return views.cats_db

@register.inclusion_tag('women/list_categories.html', name='show_cats')
def show_categories():
    cats = views.cats_db
    return {'cats': cats}
