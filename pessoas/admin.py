from django.contrib import admin
from .models import Perfil
from .models import Curtida

# Register your models here.
admin.site.register(Perfil)

@admin.register(Curtida)
class CurtidaAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'filme', 'criado_em')