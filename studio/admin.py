from django.contrib import admin
from .models import Artwork
@admin.register(Artwork)
class ArtworkAdmin(admin.ModelAdmin):
    list_display = ('id','title','created_by','is_public','created_at')
    list_filter = ('is_public','created_at')
    search_fields = ('title','created_by__username')
