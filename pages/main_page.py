from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from constants import BASE_URL, DEFAULT_WAIT


class MainPage(BasePage):
    """Page Object для главной страницы (Конструктор)."""

    def open(self):
        """Открыть главную страницу."""
        self.open_page(BASE_URL)

    def wait_for_load(self):
        """Дождаться загрузки конструктора."""
        self.wait_for_visibility(MainPageLocators.CONSTRUCTOR_HEADING)

    def is_constructor_displayed(self):
        """Проверить, что отображается заголовок Конструктора."""
        return self.is_element_present(MainPageLocators.CONSTRUCTOR_HEADING)

    def click_ingredient(self):
        """Кликнуть на первый ингредиент (булку)."""
        self.click_element(MainPageLocators.FIRST_BUN)

    def is_ingredient_details_displayed(self):
        """Проверить, что открылось модальное окно ингредиента."""
        return self.is_element_present(MainPageLocators.INGREDIENT_DETAILS_HEADING)

    def close_ingredient_modal(self):
        """Закрыть модальное окно ингредиента."""
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)

    def is_modal_closed(self):
        """Проверить, что модальное окно закрылось."""
        try:
            self.wait_for_invisibility(MainPageLocators.INGREDIENT_DETAILS_HEADING)
            return True
        except Exception:
            return False

    def wait_for_counter_update(self):
        """Дождаться обновления каунтера ингредиента после добавления."""
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.text_to_be_present_in_element(MainPageLocators.INGREDIENT_COUNTER, "2")
        )

    def get_ingredient_counter(self):
        """Получить значение счётчика первого ингредиента."""
        return self.get_text(MainPageLocators.INGREDIENT_COUNTER)

    def add_bun_to_order(self):
        """Добавить булку в заказ перетаскиванием."""
        self.drag_and_drop(
            MainPageLocators.FIRST_BUN,
            MainPageLocators.CONSTRUCTOR_AREA
        )
        self.wait_for_counter_update()

    def click_place_order(self):
        """Нажать кнопку «Оформить заказ»."""
        self.click_element(MainPageLocators.ORDER_BUTTON)

    def wait_for_order_modal(self):
        """Дождаться появления модального окна с номером заказа."""
        self.wait_for_visibility(MainPageLocators.ORDER_ID_LABEL)

    def is_order_status_displayed(self):
        """Проверить, что отображается текст «Ваш заказ начали готовить»."""
        return self.is_element_present(MainPageLocators.ORDER_STATUS_TEXT)

    def get_order_number(self):
        """Получить номер оформленного заказа."""
        self.wait_for_order_modal()
        # Ожидание, пока номер заказа загрузится (не будет «9999»)
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            lambda d: self.get_text(MainPageLocators.ORDER_NUMBER) not in ("", "9999")
        )
        return self.get_text(MainPageLocators.ORDER_NUMBER)

    def close_order_modal(self):
        """Закрыть модальное окно заказа."""
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
