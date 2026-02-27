from selenium.webdriver.common.by import By


class ForgotPasswordLocators:
    """Локаторы страницы восстановления пароля."""

    EMAIL_INPUT = (By.XPATH, "//div[./label[text()='Email']]//input")
    RECOVER_BUTTON = (By.XPATH, "//button[text()='Восстановить']")
    HEADING = (By.XPATH, "//h2[text()='Восстановление пароля']")
