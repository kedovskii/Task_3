from selenium.webdriver.common.by import By


class LoginPageLocators:
    """Локаторы страницы авторизации."""

    EMAIL_INPUT = (By.XPATH, "//div[./label[text()='Email']]//input")
    PASSWORD_INPUT = (By.XPATH, "//div[./label[text()='Пароль']]//input")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    RECOVER_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    LOGIN_HEADING = (By.XPATH, "//h2[text()='Вход']")
