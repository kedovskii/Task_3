from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators
from constants import FEED_PAGE, DEFAULT_WAIT


class OrderFeedPage(BasePage):
    """Page Object для страницы «Лента заказов»."""

    def open(self):
        """Открыть страницу Ленты заказов."""
        self.open_page(FEED_PAGE)

    def wait_for_load(self):
        """Дождаться загрузки ленты заказов."""
        self.wait_for_visibility(OrderFeedLocators.FEED_HEADING)

    def is_feed_displayed(self):
        """Проверить, что отображается лента заказов."""
        return self.is_element_present(OrderFeedLocators.FEED_HEADING)

    def click_first_order(self):
        """Кликнуть на первый заказ в ленте."""
        self.click_element(OrderFeedLocators.FEED_ORDER_ITEM)

    def is_order_details_displayed(self):
        """Проверить, что открылось модальное окно с деталями заказа."""
        return self.is_element_present(OrderFeedLocators.ORDER_DETAILS_HEADING)

    def get_total_counter(self):
        """Получить значение счётчика «Выполнено за все время»."""
        return int(self.get_text(OrderFeedLocators.TOTAL_COUNTER))

    def get_today_counter(self):
        """Получить значение счётчика «Выполнено за сегодня»."""
        return int(self.get_text(OrderFeedLocators.TODAY_COUNTER))

    def wait_for_counter_change(self, old_value, counter_type="total"):
        """Дождаться изменения счётчика относительно старого значения."""
        locator = (
            OrderFeedLocators.TOTAL_COUNTER
            if counter_type == "total"
            else OrderFeedLocators.TODAY_COUNTER
        )
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            lambda d: int(self.get_text(locator)) > old_value
        )

    def get_in_progress_orders(self):
        """Получить список номеров заказов в разделе «В работе»."""
        try:
            elements = self.wait.until(
                EC.presence_of_all_elements_located(OrderFeedLocators.IN_PROGRESS_ORDERS)
            )
            return [el.text.strip() for el in elements]
        except Exception:
            return []

    def wait_for_order_in_progress(self, order_number):
        """Дождаться появления заказа в разделе «В работе»."""
        try:
            WebDriverWait(self.driver, DEFAULT_WAIT).until(
                lambda d: any(
                    order_number in el.text
                    for el in d.find_elements(*OrderFeedLocators.IN_PROGRESS_ORDERS)
                )
            )
            return True
        except Exception:
            return False

    def get_feed_order_numbers(self):
        """Получить все номера заказов, отображаемых в ленте."""
        elements = self.wait.until(
            EC.presence_of_all_elements_located(OrderFeedLocators.FEED_ORDER_ITEM)
        )
        numbers = []
        for el in elements:
            text = el.text
            # Номер заказа в формате #0353231
            for part in text.split("\n"):
                part = part.strip()
                if part.startswith("#"):
                    numbers.append(part.lstrip("#").lstrip("0"))
                    break
        return numbers

    def close_order_modal(self):
        """Закрыть модальное окно заказа."""
        from locators.main_page_locators import MainPageLocators
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
