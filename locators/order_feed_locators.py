from selenium.webdriver.common.by import By


class OrderFeedLocators:
    """Локаторы страницы «Лента заказов»."""

    FEED_HEADING = (By.XPATH, "//h1[text()='Лента заказов']")

    # Список заказов
    FEED_ORDER_ITEM = (By.CSS_SELECTOR, "[class*='OrderHistory_listItem']")

    # Модальное окно заказа
    ORDER_DETAILS_MODAL = (By.CSS_SELECTOR, "section[class*='Modal']")
    ORDER_DETAILS_HEADING = (By.XPATH, "//p[text()='Cостав']")

    # Счётчики
    TOTAL_COUNTER = (
        By.XPATH,
        "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class,'OrderFeed_number')]"
    )
    TODAY_COUNTER = (
        By.XPATH,
        "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class,'OrderFeed_number')]"
    )

    # Раздел «В работе»
    IN_PROGRESS_ORDERS = (
        By.XPATH,
        "//p[text()='В работе:']/..//ul[contains(@class,'orderListReady')]//li"
    )
    IN_PROGRESS_SECTION = (By.XPATH, "//p[text()='В работе:']/parent::div")

    # Текст, когда нет заказов в работе
    ALL_DONE_TEXT = (By.XPATH, "//p[text()='Все текущие заказы готовы!']")
