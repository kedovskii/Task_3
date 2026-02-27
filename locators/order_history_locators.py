from selenium.webdriver.common.by import By


class OrderHistoryLocators:
    """Локаторы страницы «История заказов»."""

    ORDER_HISTORY_ITEM = (By.CSS_SELECTOR, "[class*='OrderHistory_listItem']")
    ORDER_NUMBER_TEXT = (
        By.CSS_SELECTOR,
        "[class*='OrderHistory_listItem'] p[class*='text_type_digits-default']"
    )
