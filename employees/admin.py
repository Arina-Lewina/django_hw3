"""Административные модели приложения employees."""

from django.contrib import admin

from .models import Employee, EmployeeImage


class EmployeeImageInline(admin.TabularInline):
    """Галерея изображений на странице сотрудника."""

    model = EmployeeImage
    extra = 1


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    """Админка сотрудников с галереей изображений."""

    list_display = (
        "last_name",
        "first_name",
        "gender",
        "experience_days",
        "workplace",
    )
    search_fields = ("first_name", "last_name")
    inlines = (EmployeeImageInline,)
