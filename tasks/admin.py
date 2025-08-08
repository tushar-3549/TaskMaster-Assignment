from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'due_date', 'priority', 'completed', 'created_at')
    list_filter = ('priority', 'completed', 'due_date')
    search_fields = ('title', 'description', 'user__username')
    ordering = ('-created_at',)
