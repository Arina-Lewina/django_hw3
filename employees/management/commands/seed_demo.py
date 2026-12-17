"""Наполняет базу демонстрационными данными."""

from io import BytesIO

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw

from employees.models import Employee, EmployeeImage
from workplaces.models import Workplace

WORKPLACES = [
    (1, "Стол у окна, два монитора"),
    (2, "Переговорная зона"),
    (3, "Тихий угол, несколько мониторов"),
]

EMPLOYEES = [
    {
        "first_name": "Анна",
        "last_name": "Иванова",
        "gender": "F",
        "experience_days": 700,
        "skills": "Python, Django, SQL",
        "workplace": 1,
    },
    {
        "first_name": "Пётр",
        "last_name": "Смирнов",
        "gender": "M",
        "experience_days": 400,
        "skills": "JavaScript, HTML, Git",
        "workplace": 2,
    },
    {
        "first_name": "Мария",
        "last_name": "Петрова",
        "gender": "F",
        "experience_days": 250,
        "skills": "Python, SQL, Git",
        "workplace": 3,
    },
]

IMAGE_COLORS = [
    (94, 114, 228),
    (240, 150, 90),
    (86, 172, 141),
]


def make_image(color):
    """Генерирует простую PNG-картинку для галереи."""
    image = Image.new("RGB", (600, 400), color)
    draw = ImageDraw.Draw(image)
    draw.ellipse((200, 100, 400, 300), fill="white")
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return ContentFile(buffer.getvalue())


class Command(BaseCommand):
    """python manage.py seed_demo — тестовые данные для проверки."""

    help = "Создаёт демонстрационных сотрудников с галереями."

    def handle(self, *args, **options):
        """Создаёт рабочие места, сотрудников и изображения галерей."""
        workplaces = {
            number: Workplace.objects.get_or_create(
                number=number, defaults={"description": desc}
            )[0]
            for number, desc in WORKPLACES
        }
        for number, data in enumerate(EMPLOYEES):
            employee, created = Employee.objects.get_or_create(
                first_name=data["first_name"],
                last_name=data["last_name"],
                defaults={
                    "gender": data["gender"],
                    "experience_days": data["experience_days"],
                    "skills": data["skills"],
                    "workplace": workplaces[data["workplace"]],
                },
            )
            if not created:
                continue
            for order in range(2):
                image = EmployeeImage(employee=employee, order=order)
                image.image.save(
                    f"gallery-{number}-{order}.png",
                    make_image(IMAGE_COLORS[number % len(IMAGE_COLORS)]),
                    save=True,
                )
        self.stdout.write(self.style.SUCCESS("Демо-данные созданы."))
