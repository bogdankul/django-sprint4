# Блогикум — спринт 4

Учебное Django-приложение с публикациями, авторизацией, профилями и комментариями.
Фильтрация публикаций, подсчёт комментариев и пагинация вынесены в модуль queries.py.

## Запуск (Python 3.12)
- Установить зависимости: `python -m pip install -r requirements.txt`.
- Выполнить миграции: `python blogicum/manage.py migrate`.
- При необходимости загрузить демонстрационные записи: `python blogicum/manage.py loaddata db.json`.
- Запустить сервер: `python blogicum/manage.py runserver`.

Проверка: `python -m pytest` и `python -m flake8 blogicum`.

Настройки предназначены для локальной учебной разработки.
