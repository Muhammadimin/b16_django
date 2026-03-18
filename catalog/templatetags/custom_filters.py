from django import template

register = template.Library()


@register.filter
def exited(value):
    return f"{value}!!!"


@register.filter
def lower_reg(value):
    return value.title()