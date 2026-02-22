import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from api.user_api import UserAPI
from api.order_api import OrderAPI
from helpers.user_helper import generate_user_data
from pages.login_page import LoginPage
from pages.main_page import MainPage
from constants import LOGIN_RETRIES, LOGIN_RETRY_DELAY


def pytest_addoption(parser):
    parser.addoption(
        "--browser", action="store", default="chrome",
        help="Браузер для запуска тестов: chrome или firefox"
    )


# --------------- Selenium-фикстуры ---------------

@pytest.fixture
def driver(request):
    """Создание и закрытие WebDriver для каждого теста."""
    browser = request.config.getoption("--browser")
    if browser == "firefox":
        options = FirefoxOptions()
        web_driver = webdriver.Firefox(options=options)
    else:
        options = ChromeOptions()
        web_driver = webdriver.Chrome(options=options)
    web_driver.maximize_window()
    yield web_driver
    web_driver.quit()


# --------------- API-фикстуры ---------------

@pytest.fixture
def user_api():
    """Экземпляр UserAPI."""
    return UserAPI()


@pytest.fixture
def order_api():
    """Экземпляр OrderAPI."""
    return OrderAPI()


def _register_with_retry(user_api, user_data):
    """Регистрация пользователя с повторными попытками."""
    response = None
    for _ in range(LOGIN_RETRIES):
        response = user_api.create_user(user_data)
        if response.status_code == 200:
            return response
        time.sleep(LOGIN_RETRY_DELAY)
    return response


def _login_with_retry(user_api, email, password):
    """Логин с повторными попытками."""
    credentials = {"email": email, "password": password}
    for _ in range(LOGIN_RETRIES):
        response = user_api.login_user(credentials)
        if response.status_code == 200:
            return response.json().get("accessToken")
        time.sleep(LOGIN_RETRY_DELAY)
    return None


@pytest.fixture
def create_user(user_api):
    """Создание пользователя через API перед тестом и удаление после."""
    user_data = generate_user_data()
    response = _register_with_retry(user_api, user_data)

    token = None
    if response and response.status_code == 200:
        token = response.json().get("accessToken")
        fresh_token = _login_with_retry(
            user_api, user_data["email"], user_data["password"]
        )
        if fresh_token:
            token = fresh_token

    yield {"data": user_data, "token": token}

    # Удаление пользователя после теста
    if token:
        user_api.delete_user(token)


@pytest.fixture
def ingredients(order_api):
    """Получение списка ингредиентов из API."""
    response = order_api.get_ingredients()
    return response.json()["data"]


# --------------- Комбинированные фикстуры ---------------

@pytest.fixture
def logged_in_driver(driver, create_user):
    """Браузер с авторизованным пользователем.

    Авторизация выполняется через UI-логин.
    """
    login_page = LoginPage(driver)
    login_page.login(
        create_user["data"]["email"],
        create_user["data"]["password"]
    )
    # Ждём загрузку главной страницы после логина
    main_page = MainPage(driver)
    main_page.wait_for_load()
    return driver



