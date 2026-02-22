# Task_3: UI-тестирование Stellar Burgers

## Структура

```
Task_3/
├── conftest.py               # Общие фикстуры (драйвер, создание пользователя, авторизация)
├── constants.py              # URL, эндпоинты, таймауты
├── pytest.ini
├── requirements.txt
├── api/
│   ├── user_api.py           # Методы API для пользователя
│   └── order_api.py          # Методы API для заказов
├── helpers/
│   └── user_helper.py        # Генерация тестовых данных
├── locators/
│   ├── header_locators.py    # Локаторы навигации в шапке
│   ├── login_page_locators.py
│   ├── forgot_password_locators.py
│   ├── reset_password_locators.py
│   ├── main_page_locators.py
│   ├── profile_page_locators.py
│   ├── order_feed_locators.py
│   └── order_history_locators.py
├── pages/
│   ├── base_page.py          # Базовый Page Object с общими методами
│   ├── login_page.py
│   ├── forgot_password_page.py
│   ├── reset_password_page.py
│   ├── main_page.py
│   ├── profile_page.py
│   ├── order_feed_page.py
│   └── order_history_page.py
└── tests/
    ├── test_password_recovery.py   # 3 теста: восстановление пароля
    ├── test_personal_account.py    # 3 теста: личный кабинет
    ├── test_main_functionality.py  # 6 тестов: основной функционал
    └── test_order_feed.py          # 5 тестов: лента заказов
```

Итого: **17 тестов**.

## Запуск

### Установка зависимостей
```bash
pip install -r requirements.txt
```

### Запуск тестов (Chrome по умолчанию)
```bash
cd Task_3
pytest tests/ -v
```

### Запуск тестов в Firefox
```bash
pytest tests/ -v --browser=firefox
```

### Запуск конкретного файла / теста
```bash
# Один файл
pytest tests/test_order_feed.py -v

# Один тест
pytest tests/test_order_feed.py::TestOrderFeed::test_click_order_opens_details -v
```

### Allure-отчёт
```bash
pytest tests/ -v --alluredir=allure-results
allure serve allure-results
```

## Покрытие

| Раздел | Тесты |
|---|---|
| Восстановление пароля | переход на страницу, ввод почты и «Восстановить», показать/скрыть пароль |
| Личный кабинет | переход в кабинет, история заказов, выход из аккаунта |
| Основной функционал | Конструктор, Лента заказов, детали ингредиента, закрытие модалки, каунтер, оформление заказа |
| Лента заказов | детали заказа, заказы в истории и ленте, счётчик за всё время, счётчик за сегодня, заказ в работе |

## Note

- Тестовый пользователь создаётся через API перед тестом и удаляется после.
- Авторизация в браузере выполняется через UI-логин (страница `/login`).
- Кроссбраузерность: поддержка Chrome и Firefox через `--browser` параметр.
- Drag-and-drop ингредиентов реализован через JavaScript для совместимости с react-dnd.
- Явные ожидания (`WebDriverWait`) вместо `time.sleep` во всех тестах и page-объектах.
- HTTP-запросы к API используют `requests.Session` с автоматическими повторами при ошибках соединения.
