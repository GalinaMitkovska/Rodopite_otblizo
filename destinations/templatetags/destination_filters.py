from django import template

register = template.Library()


@register.filter
def truncate_description(value, max_length=100):
    if not value:
        return ''

    if len(value) <= max_length:
        return value

    return value[:max_length] + '...'