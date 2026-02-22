from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.order_history_locators import OrderHistoryLocators
from constants import ORDER_HISTORY_PAGE


class OrderHistoryPage(BasePage):
    """Page Object для страницы «История заказов»."""

    def open(self):
        """Открыть страницу истории заказов."""
        self.open_page(ORDER_HISTORY_PAGE)

    def wait_for_load(self):
        """Дождаться загрузки истории заказов."""
        self.wait_for_url_contains("/account/order-history")

    def get_order_numbers(self):
        """Получить все номера заказов из истории."""
        elements = self.wait.until(
            EC.presence_of_all_elements_located(OrderHistoryLocators.ORDER_NUMBER_TEXT)
        )
        return [el.text.strip().lstrip("#").lstrip("0") for el in elements]
