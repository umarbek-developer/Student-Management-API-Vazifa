from django.contrib import admin
from .models import Students


@admin.register(Students)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'full_name', 'age', 'email', 'phone', 'group_name']
    search_fields = ['full_name', 'email', 'phone']
    list_filter = ['group_name', 'created_at']