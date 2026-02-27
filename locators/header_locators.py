from selenium.webdriver.common.by import By


class HeaderLocators:
    """Локаторы навигации в шапке сайта."""

    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']/parent::a")
    ORDER_FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")
    PERSONAL_ACCOUNT_LINK = (By.XPATH, "//p[text()='Личный Кабинет']/parent::a")
