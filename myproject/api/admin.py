from django.contrib import admin
from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'completed', 'created_at', 'updated_at']
    
    search_fields = ['title', 'description']
    
    list_filter = ['completed', 'created_at']
    
    list_editable = ['completed']
    
    list_per_page = 20
    
    fields = ['title', 'description', 'completed']
    
    readonly_fields = ['created_at', 'updated_at']