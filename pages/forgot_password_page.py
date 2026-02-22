from pages.base_page import BasePage
from locators.forgot_password_locators import ForgotPasswordLocators
from constants import FORGOT_PASSWORD_PAGE


class ForgotPasswordPage(BasePage):
    """Page Object для страницы восстановления пароля."""

    def open(self):
        """Открыть страницу восстановления пароля."""
        self.open_page(FORGOT_PASSWORD_PAGE)

    def wait_for_load(self):
        """Дождаться загрузки страницы."""
        self.wait_for_visibility(ForgotPasswordLocators.HEADING)

    def enter_email(self, email):
        """Ввести email."""
        self.set_input_value(ForgotPasswordLocators.EMAIL_INPUT, email)

    def click_recover(self):
        """Нажать кнопку «Восстановить»."""
        self.click_element(ForgotPasswordLocators.RECOVER_BUTTON)
