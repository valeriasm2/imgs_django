from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html

from .models import Imatge, Llibre, Usuari

class ImatgeInline(admin.TabularInline):
    model = Imatge
    extra = 1
    readonly_fields = ('vista_previa',)

    def vista_previa(self, obj):
        if obj.imatge:
            return format_html(
                '<div style="display:flex; gap:10px;">'
                '<img src="{}" width="100" style="object-fit: cover; border:1px solid #ccc;"/>'
                '</div>', obj.imatge.url
            )
        return "-"
    vista_previa.short_description = 'Previsualització'

class LlibreAdmin(admin.ModelAdmin):
    inlines = [ImatgeInline]

    # Previsualización principal tipo galería
    readonly_fields = ('galeria',)

    def galeria(self, obj):
        if obj.imatges.exists():
            html = '<div style="display:flex; flex-wrap: wrap; gap:10px;">'
            for img in obj.imatges.all():
                html += f'<img src="{img.imatge.url}" width="150" style="object-fit: cover; border:1px solid #ccc;" />'
            html += '</div>'
            return format_html(html)
        return "No hi ha imatges"
    galeria.short_description = 'Galeria'

class UsuariAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
            ("Altres dades (API auth)", {
                'fields': ('auth_token',),
            }),
    )
    readonly_fields = ("auth_token",)


admin.site.register(Llibre, LlibreAdmin)
admin.site.register(Usuari, UsuariAdmin)