import allure

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.order_history_page import OrderHistoryPage
from pages.profile_page import ProfilePage
from api.order_api import OrderAPI


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Клик на заказ открывает всплывающее окно с деталями")
    def test_click_order_opens_details(self, driver):
        feed_page = OrderFeedPage(driver)
        feed_page.open()
        feed_page.wait_for_load()
        feed_page.click_first_order()
        assert feed_page.is_order_details_displayed()
        

    @allure.title("Заказы пользователя из «Истории заказов» отображаются в «Ленте заказов»")
    def test_user_orders_appear_in_feed(self, logged_in_driver, create_user, ingredients):
        # Создаём заказ через API
        order_api = OrderAPI()
        order_data = {"ingredients": [ingredients[0]["_id"]]}
        response = order_api.create_order(order_data, token=create_user["token"])
        order_number = str(response.json()["order"]["number"])

        # Переходим в Личный кабинет → История заказов
        main_page = MainPage(logged_in_driver)
        main_page.click_personal_account_link()
        profile_page = ProfilePage(logged_in_driver)
        profile_page.wait_for_load()
        profile_page.click_order_history()

        # Получаем номера заказов из Истории заказов
        history_page = OrderHistoryPage(logged_in_driver)
        history_page.wait_for_load()
        history_orders = history_page.get_order_numbers()

        # Проверяем наличие созданного заказа в Ленте заказов
        feed_page = OrderFeedPage(logged_in_driver)
        feed_page.open()
        feed_page.wait_for_load()
        feed_orders = feed_page.get_feed_order_numbers()
        assert order_number in feed_orders, (
            f"\nЗаказ: {order_number}\nЛента: {feed_orders}"
        )
        

    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_counter_increases(self, logged_in_driver, create_user, ingredients):
        feed_page = OrderFeedPage(logged_in_driver)
        feed_page.open()
        feed_page.wait_for_load()
        total_before = feed_page.get_total_counter()

        # Создаём заказ через API
        order_api = OrderAPI()
        order_data = {"ingredients": [ingredients[0]["_id"]]}
        order_api.create_order(order_data, token=create_user["token"])

        # Обновляем страницу и проверяем счётчик
        logged_in_driver.refresh()
        feed_page.wait_for_load()
        feed_page.wait_for_counter_change(total_before, counter_type="total")
        total_after = feed_page.get_total_counter()
        assert total_after > total_before
        

    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_counter_increases(self, logged_in_driver, create_user, ingredients):
        feed_page = OrderFeedPage(logged_in_driver)
        feed_page.open()
        feed_page.wait_for_load()
        today_before = feed_page.get_today_counter()

        # Создаём заказ через API
        order_api = OrderAPI()
        order_data = {"ingredients": [ingredients[0]["_id"]]}
        order_api.create_order(order_data, token=create_user["token"])

        # Обновляем страницу и проверяем счётчик
        logged_in_driver.refresh()
        feed_page.wait_for_load()
        feed_page.wait_for_counter_change(today_before, counter_type="today")
        today_after = feed_page.get_today_counter()
        assert today_after > today_before
       

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_order_appears_in_progress(self, logged_in_driver, create_user):
        main_page = MainPage(logged_in_driver)
        main_page.open()
        main_page.wait_for_load()
        main_page.add_bun_to_order()
        main_page.click_place_order()

        order_number = main_page.get_order_number()
        main_page.close_order_modal()

        # Переходим в Ленту заказов и ждём появления заказа в «В работе»
        feed_page = OrderFeedPage(logged_in_driver)
        feed_page.open()
        feed_page.wait_for_load()

        assert feed_page.wait_for_order_in_progress(order_number)
        
