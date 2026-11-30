from django import template
from destinations.models import Destination

register = template.Library()


@register.simple_tag
def destination_count():
    return Destination.objects.count()