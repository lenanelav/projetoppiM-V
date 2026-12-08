from django.core.exceptions import PermissionDenied

def eh_editor(user):
    return user.is_authenticated and (
        user.is_superuser or user.groups.filter(name='Editores').exists()
    )

def usuario_editor(user):
    if eh_editor(user):
        return True
    raise PermissionDenied   # vira 403 para usuário comum