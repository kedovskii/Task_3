import allure

from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from constants import ORDER_HISTORY_PATH, LOGIN_PATH


@allure.feature("Личный кабинет")
class TestPersonalAccount:

    @allure.title("Переход по клику на «Личный кабинет»")
    def test_navigate_to_personal_account(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        main_page.wait_for_load()
        main_page.click_personal_account_link()

        profile_page = ProfilePage(logged_in_driver)
        profile_page.wait_for_load()

        assert profile_page.is_profile_page_displayed()

    @allure.title("Переход в раздел «История заказов»")
    def test_navigate_to_order_history(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        main_page.wait_for_load()
        main_page.click_personal_account_link()

        profile_page = ProfilePage(logged_in_driver)
        profile_page.wait_for_load()
        profile_page.click_order_history()
        profile_page.wait_for_url_contains(ORDER_HISTORY_PATH)

        assert profile_page.url_contains(ORDER_HISTORY_PATH)

    @allure.title("Выход из аккаунта")
    def test_logout(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        main_page.wait_for_load()
        main_page.click_personal_account_link()

        profile_page = ProfilePage(logged_in_driver)
        profile_page.wait_for_load()
        profile_page.click_logout()
        profile_page.wait_for_logout()

        assert profile_page.url_contains(LOGIN_PATH)
