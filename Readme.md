# Task_2

## Тестирование API Stellar Burgers

Проект содержит автотесты для API сервиса Stellar Burgers.

## Что проверяется

- Создание пользователя
- Логин пользователя
- Изменение данных пользователя
- Создание заказа
- Получение заказов конкретного пользователя

## Используемые технологии

- Python
- Pytest
- Requests
- Allure

## Структура проекта

- `tests` — тесты API
- `conftest.py` — фикстуры
- `helpers.py` — генерация тестовых данных
- `data.py` — тестовые данные и сообщения
- `urls.py` — адреса API
- `requirements.txt` — зависимости проекта
- `.gitignore` — игнорируемые файлы и папки

## Запуск тестов

```bash
pytest -v
```

## Запуск тестов с Allure

```bash
pytest -v --alluredir=allure_results
```

## Просмотр Allure-отчёта

```bash
allure serve allure_results
```