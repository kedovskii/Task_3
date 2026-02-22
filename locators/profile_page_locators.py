from selenium.webdriver.common.by import By


class ProfilePageLocators:
    """Локаторы страницы личного кабинета."""

    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    PROFILE_HEADING = (By.XPATH, "//p[contains(text(),'изменить свои персональные данные')]")
