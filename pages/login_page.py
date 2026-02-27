from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators
from constants import LOGIN_PAGE


class LoginPage(BasePage):
    """Page Object для страницы авторизации."""

    def open(self):
        """Открыть страницу логина."""
        self.open_page(LOGIN_PAGE)

    def wait_for_load(self):
        """Дождаться загрузки страницы логина."""
        self.wait_for_visibility(LoginPageLocators.LOGIN_HEADING)

    def enter_email(self, email):
        """Ввести email."""
        self.set_input_value(LoginPageLocators.EMAIL_INPUT, email)

    def enter_password(self, password):
        """Ввести пароль."""
        self.set_input_value(LoginPageLocators.PASSWORD_INPUT, password)

    def click_login(self):
        """Нажать кнопку «Войти»."""
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    def click_recover_password(self):
        """Нажать ссылку «Восстановить пароль»."""
        self.click_element(LoginPageLocators.RECOVER_PASSWORD_LINK)

    def login(self, email, password):
        """Полный цикл авторизации через UI."""
        self.open()
        self.wait_for_load()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
