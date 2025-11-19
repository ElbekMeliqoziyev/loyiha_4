from django.contrib import admin

from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title','is_active','created_at']
    search_fields = ['title', 'desc' ]
    list_filter = ['created_at','is_active']
    
