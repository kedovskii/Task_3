from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from constants import DEFAULT_WAIT
from locators.header_locators import HeaderLocators


class BasePage:
    """Базовая страница с общими методами для всех Page Object."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_WAIT)

    def open_page(self, url):
        """Открыть страницу по URL."""
        self.driver.get(url)

    def get_current_url(self):
        """Получить текущий URL."""
        return self.driver.current_url

    def find_element(self, locator):
        """Найти элемент с ожиданием."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all_elements(self, locator):
        """Найти все элементы с ожиданием."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def wait_until(self, condition):
        """Дождаться выполнения условия."""
        return self.wait.until(condition)

    def wait_for_text_in_element(self, locator, text):
        """Дождаться появления текста в элементе."""
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))

    def click_element(self, locator):
        """Дождаться кликабельности и кликнуть."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            self.driver.execute_script("arguments[0].click();", element)

    def set_input_value(self, locator, value):
        """Очистить поле и ввести значение."""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(value)

    def get_text(self, locator):
        """Получить текст элемента."""
        return self.find_element(locator).text

    def wait_for_url_contains(self, url_part):
        """Дождаться, пока URL будет содержать указанную подстроку."""
        self.wait.until(EC.url_contains(url_part))

    def url_contains(self, url_part):
        """Проверить, содержит ли текущий URL указанную подстроку."""
        return url_part in self.driver.current_url

    def refresh(self):
        """Обновить текущую страницу."""
        self.driver.refresh()

    def wait_for_visibility(self, locator):
        """Дождаться видимости элемента."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_invisibility(self, locator):
        """Дождаться исчезновения элемента."""
        self.wait.until(EC.invisibility_of_element_located(locator))

    def is_element_present(self, locator):
        """Проверить наличие элемента на странице."""
        try:
            self.wait.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def scroll_to_element(self, locator):
        """Прокрутить до элемента."""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def drag_and_drop(self, source_locator, target_locator):
        """Перетаскивание элемента через JavaScript (для react-dnd)."""
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        self.driver.execute_script("""
            var source = arguments[0];
            var target = arguments[1];
            var dataTransfer = new DataTransfer();

            source.dispatchEvent(new DragEvent('dragstart', {
                bubbles: true, cancelable: true, dataTransfer: dataTransfer
            }));
            target.dispatchEvent(new DragEvent('dragenter', {
                bubbles: true, cancelable: true, dataTransfer: dataTransfer
            }));
            target.dispatchEvent(new DragEvent('dragover', {
                bubbles: true, cancelable: true, dataTransfer: dataTransfer
            }));
            target.dispatchEvent(new DragEvent('drop', {
                bubbles: true, cancelable: true, dataTransfer: dataTransfer
            }));
            source.dispatchEvent(new DragEvent('dragend', {
                bubbles: true, cancelable: true, dataTransfer: dataTransfer
            }));
        """, source, target)

    # Методы навигации через шапку

    def click_constructor_link(self):
        """Клик по ссылке «Конструктор» в шапке."""
        self.click_element(HeaderLocators.CONSTRUCTOR_LINK)

    def click_order_feed_link(self):
        """Клик по ссылке «Лента Заказов» в шапке."""
        self.click_element(HeaderLocators.ORDER_FEED_LINK)

    def click_personal_account_link(self):
        """Клик по ссылке «Личный Кабинет» в шапке."""
        self.click_element(HeaderLocators.PERSONAL_ACCOUNT_LINK)
