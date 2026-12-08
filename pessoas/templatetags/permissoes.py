from django import template
from pessoas.permissions import eh_editor

register = template.Library()

@register.filter
def pode_editar(user):
    return eh_editor(user)