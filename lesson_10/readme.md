# Автотесты SauceDemo с Allure

Тест оформления заказа на сайте https://www.saucedemo.com/ с использованием паттерна Page Object и отчётом Allure.

## Установка

1. Установите зависимости:
```bash
pip install -r requirements.txt
```
2. Установите [Allure Commandline](https://allurereport.org/docs/install/) (требуется Java).

## Запуск тестов

Из корневой папки проекта выполните:
```bash
pytest lesson_10 --alluredir=lesson_10/allure-results
```

Результаты запуска сохранятся в папку `lesson_10/allure-results`.

## Просмотр отчёта

```bash
allure serve lesson_10/allure-results
```

Отчёт откроется в браузере автоматически.
