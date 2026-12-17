from django.db import models

from workplaces.models import Workplace


class Employee(models.Model):
    GENDER_CHOICES = [
        ("M", "Мужской"),
        ("F", "Женский"),
    ]

    first_name = models.CharField("Имя", max_length=100)
    last_name = models.CharField("Фамилия", max_length=100)
    gender = models.CharField("Пол", max_length=1, choices=GENDER_CHOICES)
    experience_days = models.PositiveIntegerField("Стаж (дни)", default=0)
    skills = models.TextField("Навыки", blank=True)
    workplace = models.ForeignKey(
        Workplace,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Рабочее место",
    )

    def __str__(self):
        return f"{self.last_name} {self.first_name}"


def employee_image_path(instance, filename):
    """Путь хранения изображения в MEDIA_ROOT."""
    return f"employees/{instance.employee_id}/{filename}"


class EmployeeImage(models.Model):
    """Изображение необязательной галереи сотрудника.

    Галерея не обязательна к заполнению: у сотрудника может не быть
    ни одного изображения. Поле order хранит порядковый номер
    изображения в последовательности для ранжирования в выборке.
    """

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Сотрудник",
    )
    image = models.ImageField("Изображение", upload_to=employee_image_path)
    order = models.PositiveSmallIntegerField("Порядковый номер", default=0)

    class Meta:
        verbose_name = "изображение сотрудника"
        verbose_name_plural = "изображения сотрудников"
        ordering = ("order", "pk")
        constraints = [
            models.UniqueConstraint(
                fields=("employee", "order"),
                name="unique_employee_image_order",
            ),
        ]

    def __str__(self):
        return f"Изображение №{self.order} сотрудника {self.employee}"
