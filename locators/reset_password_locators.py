from selenium.webdriver.common.by import By


class ResetPasswordLocators:
    """Локаторы страницы сброса пароля."""

    PASSWORD_INPUT = (By.XPATH, "//div[./label[text()='Пароль']]//input")
    SHOW_HIDE_BUTTON = (By.XPATH, "//div[contains(@class,'input__icon')]")
    PASSWORD_FIELD_ACTIVE = (By.XPATH, "//div[contains(@class,'input_status_active')]")
