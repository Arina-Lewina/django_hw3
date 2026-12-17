# django_hw3 — «Представления (views) и шаблоны (templates)»

ДЗ-3 курса Django, построено поверх проекта из ДЗ-2 (приложения
`employees` и `workplaces`).

## Что реализовано

- Шаблоны подключены на уровне проекта (папка `templates/`, настройка `TEMPLATES["DIRS"]`).
- Статические (`static_dev/`) и медиа (`media/`) файлы подключены на уровне проекта.
- К модели `Employee` добавлена необязательная галерея изображений
  (`EmployeeImage`): у одного сотрудника много изображений, у каждого —
  порядковый номер `order` для ранжирования в выборке.
- Файлы изображений удаляются с диска при удалении записи из БД
  (сигнал `post_delete` в `employees/signals.py`).
- Главная страница (`/`) — описание проекта и карточки сотрудников.
- Список сотрудников (`/employees/`) — карточки сотрудников.
- Подробная карточка (`/employees/<id>/`) — имя, фамилия, пол, навыки,
  стаж, рабочее место, галерея. Доступна только авторизованным
  пользователям (`LoginRequiredMixin`).
- Все страницы наследуются от `templates/base.html`.
- Карточка сотрудника реиспользуется через `{% include %}` на главной
  и в списке (`employees/templates/employees/includes/employee_card.html`).
- Код соответствует PEP 8 (проверено flake8) и coding style Django.

## Запуск

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo   # необязательно: тестовые сотрудники и картинки
python manage.py runserver
```

- Сайт: http://127.0.0.1:8000/
- Админка: http://127.0.0.1:8000/admin/ (загружайте галерею там)
