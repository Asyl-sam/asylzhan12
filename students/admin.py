from django.contrib import admin
from .models import Student, Group, Club


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'age', 'group')
    list_filter = ('group',)
    search_fields = ('first_name', 'last_name')


admin.site.register(Group)
admin.site.register(Club)