import allure

from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage
from constants import FORGOT_PASSWORD_PATH, RESET_PASSWORD_PATH


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Переход на страницу восстановления пароля по кнопке «Восстановить пароль»")
    def test_navigate_to_forgot_password(self, driver):
        login_page = LoginPage(driver)
        login_page.open()
        login_page.wait_for_load()
        login_page.click_recover_password()
        login_page.wait_for_url_contains(FORGOT_PASSWORD_PATH)

        assert login_page.url_contains(FORGOT_PASSWORD_PATH)

    @allure.title("Ввод почты и клик по кнопке «Восстановить»")
    def test_enter_email_and_click_recover(self, driver, create_user):
        forgot_page = ForgotPasswordPage(driver)
        forgot_page.open()
        forgot_page.wait_for_load()
        forgot_page.enter_email(create_user["data"]["email"])
        forgot_page.click_recover()
        forgot_page.wait_for_url_contains(RESET_PASSWORD_PATH)

        assert forgot_page.url_contains(RESET_PASSWORD_PATH)

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_show_hide_password_activates_field(self, driver, create_user):
        # Переход на страницу сброса пароля через ввод почты
        forgot_page = ForgotPasswordPage(driver)
        forgot_page.open()
        forgot_page.wait_for_load()
        forgot_page.enter_email(create_user["data"]["email"])
        forgot_page.click_recover()
        forgot_page.wait_for_url_contains(RESET_PASSWORD_PATH)

        reset_page = ResetPasswordPage(driver)
        reset_page.click_show_hide_password()

        assert reset_page.is_password_field_active()
