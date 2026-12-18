import allure
from pages.feed_page import FeedPage
from pages.main_page import MainPage
from urls import Urls

@allure.feature("Проверка основной функциональности")
class TestMainFunctionality:

    @allure.title("Переход по клику на «Конструктор»")
    def test_navigate_to_constructor_success(self, driver):
        main_page = MainPage(driver)
        main_page.open_url(Urls.FEED_URL)
        main_page.click_constructor()
        assert main_page.is_constructor_displayed()

    @allure.title("Переход по клику на «Лента заказов»")
    def test_navigate_to_order_feed_success(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.click_order_feed()
        assert feed_page.is_feed_header_displayed()

    @allure.title("Появление всплывающего окна с деталями при клике на ингредиент")
    def test_click_ingredient_opens_details_modal(self, driver):
        main_page = MainPage(driver)
        main_page.click_first_ingredient()
        assert main_page.is_ingredient_modal_displayed()

    @allure.title("Закрытие всплывающего окна кликом по крестику")
    def test_close_ingredient_modal_by_cross_button(self, driver):
        main_page = MainPage(driver)
        main_page.click_first_ingredient()
        main_page.close_modal()
        assert main_page.is_ingredient_modal_closed()

    @allure.title("Увеличение счётчика ингредиента при добавлении в заказ")
    def test_add_ingredient_increases_counter(self, driver):
        main_page = MainPage(driver)
        initial_count = main_page.get_ingredient_counter()
        main_page.add_bun_to_order()
        updated_count = main_page.get_ingredient_counter()
        assert updated_count > initial_count
