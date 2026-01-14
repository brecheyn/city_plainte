from django.contrib import admin
from .models import Plainte

@admin.register(Plainte)
class PlainteAdmin(admin.ModelAdmin):
    list_display = ('nom_etudiant', 'chambre', 'numero_cite', 'types', 'status')
    search_fields = ('nom_etudiant', 'chambre', 'numero_cite')
    list_filter = ('status', 'types')
