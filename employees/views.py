"""Представления приложения employees."""

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, ListView, TemplateView

from .models import Employee


class HomeView(TemplateView):
    """Главная страница: описание проекта и карточки сотрудников."""

    template_name = "employees/home.html"

    def get_context_data(self, **kwargs):
        """Добавляет в контекст список сотрудников."""
        context = super().get_context_data(**kwargs)
        context["employees"] = Employee.objects.select_related("workplace")
        return context


class EmployeeListView(ListView):
    """Список всех сотрудников."""

    model = Employee
    context_object_name = "employees"
    template_name = "employees/employee_list.html"
    queryset = Employee.objects.select_related("workplace")


class EmployeeDetailView(LoginRequiredMixin, DetailView):
    """Подробная карточка сотрудника.

    Доступна только авторизованным пользователям: неавторизованных
    LoginRequiredMixin перенаправляет на страницу входа.
    """

    model = Employee
    context_object_name = "employee"
    template_name = "employees/employee_detail.html"

    def get_queryset(self):
        """Подгружает связанные данные одним набором запросов."""
        return Employee.objects.select_related("workplace").prefetch_related(
            "images"
        )
