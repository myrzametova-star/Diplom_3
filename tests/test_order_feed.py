import allure
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from urls import Urls

@allure.feature("Раздел «Лента заказов»")
class TestOrderFeed:

    @allure.title("Увеличение счётчика «Выполнено за всё время» при создании нового заказа")
    def test_total_orders_counter_increases_after_new_order(self, driver, created_user):
        payload, _ = created_user
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        login_page = LoginPage(driver)

        main_page.click_order_feed()
        initial_total = feed_page.get_total_orders_count()

        login_page.open_url(Urls.LOGIN_URL)
        login_page.login(payload["email"], payload["password"])
        main_page.create_order_and_get_number()

        main_page.click_order_feed()
        updated_total = feed_page.get_total_orders_count()
        assert updated_total > initial_total

    @allure.title("Увеличение счётчика «Выполнено за сегодня» при создании нового заказа")
    def test_today_orders_counter_increases_after_new_order(self, driver, created_user):
        payload, _ = created_user
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        login_page = LoginPage(driver)

        main_page.click_order_feed()
        initial_today = feed_page.get_today_orders_count()

        login_page.open_url(Urls.LOGIN_URL)
        login_page.login(payload["email"], payload["password"])
        main_page.create_order_and_get_number()

        main_page.click_order_feed()
        updated_today = feed_page.get_today_orders_count()
        assert updated_today > initial_today

    @allure.title("Появление номера оформленного заказа в разделе «В работе»")
    def test_new_order_number_appears_in_progress_section(self, driver, created_user):
        payload, _ = created_user
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        login_page = LoginPage(driver)

        login_page.open_url(Urls.LOGIN_URL)
        login_page.login(payload["email"], payload["password"])
        order_number = main_page.create_order_and_get_number()

        main_page.click_order_feed()
        in_progress_orders = feed_page.get_in_progress_orders()
        assert order_number.lstrip("0") in in_progress_orders
