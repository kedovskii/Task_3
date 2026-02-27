from pages.base_page import BasePage
from locators.profile_page_locators import ProfilePageLocators
from locators.login_page_locators import LoginPageLocators


class ProfilePage(BasePage):
    """Page Object для страницы личного кабинета."""

    def wait_for_load(self):
        """Дождаться загрузки страницы профиля."""
        self.wait_for_visibility(ProfilePageLocators.PROFILE_LINK)

    def is_profile_page_displayed(self):
        """Проверить, что отображается страница профиля."""
        return self.is_element_present(ProfilePageLocators.PROFILE_HEADING)

    def click_order_history(self):
        """Нажать ссылку «История заказов»."""
        self.click_element(ProfilePageLocators.ORDER_HISTORY_LINK)

    def click_logout(self):
        """Нажать кнопку «Выход»."""
        self.click_element(ProfilePageLocators.LOGOUT_BUTTON)

    def wait_for_logout(self):
        """Дождаться перенаправления на страницу логина после выхода."""
        self.wait_for_visibility(LoginPageLocators.LOGIN_HEADING)
