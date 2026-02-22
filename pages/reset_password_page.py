from pages.base_page import BasePage
from locators.reset_password_locators import ResetPasswordLocators


class ResetPasswordPage(BasePage):
    """Page Object для страницы сброса пароля."""

    def click_show_hide_password(self):
        """Нажать кнопку показать/скрыть пароль."""
        self.click_element(ResetPasswordLocators.SHOW_HIDE_BUTTON)

    def is_password_field_active(self):
        """Проверить, что поле пароля активно (подсвечено)."""
        return self.is_element_present(ResetPasswordLocators.PASSWORD_FIELD_ACTIVE)
