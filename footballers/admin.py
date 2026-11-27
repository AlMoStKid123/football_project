from django.contrib import admin
from .models import Footballer

@admin.register(Footballer)
class FootballerAdmin(admin.ModelAdmin):
    list_display = ('name', 'club', 'position', 'goals', 'is_favorite')
    list_filter = ('club', 'position', 'is_favorite')
    search_fields = ('name', 'club')