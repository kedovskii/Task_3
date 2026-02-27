import allure

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from constants import FEED_PAGE


@allure.feature("Основной функционал")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_navigate_to_constructor(self, driver):
        main_page = MainPage(driver)
        # Открываем другую страницу, потом переходим в Конструктор
        main_page.open_page(FEED_PAGE)
        feed_page = OrderFeedPage(driver)
        feed_page.wait_for_load()
        main_page.click_constructor_link()
        main_page.wait_for_load()

        assert main_page.is_constructor_displayed()

    @allure.title("Переход по клику на «Лента заказов»")
    def test_navigate_to_order_feed(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.wait_for_load()
        main_page.click_order_feed_link()

        feed_page = OrderFeedPage(driver)
        feed_page.wait_for_load()

        assert feed_page.is_feed_displayed()

    @allure.title("Клик на ингредиент открывает всплывающее окно с деталями")
    def test_click_ingredient_opens_details(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.wait_for_load()
        main_page.click_ingredient()

        assert main_page.is_ingredient_details_displayed()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_ingredient_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.wait_for_load()
        main_page.click_ingredient()
        main_page.is_ingredient_details_displayed()
        main_page.close_ingredient_modal()

        assert main_page.is_modal_closed()

    @allure.title("При добавлении ингредиента в заказ увеличивается каунтер")
    def test_ingredient_counter_increases(self, driver):
        main_page = MainPage(driver)
        main_page.open()
        main_page.wait_for_load()
        main_page.add_bun_to_order()

        counter = main_page.get_ingredient_counter()
        assert int(counter) > 0

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_in_user_can_place_order(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        main_page.open()
        main_page.wait_for_load()
        main_page.add_bun_to_order()
        main_page.click_place_order()

        assert main_page.is_order_status_displayed()
        order_number = main_page.get_order_number()
        assert order_number is not None
