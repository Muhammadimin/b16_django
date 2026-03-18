from django import template
from catalog.models import Category

register = template.Library()   # ← скобки обязательны

@register.simple_tag
def get_categories():
    return Category.objects.all()