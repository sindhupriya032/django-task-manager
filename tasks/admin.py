from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'complete', 'created')
    list_filter = ('complete', 'created')
    search_fields = ('title', 'user__username')
