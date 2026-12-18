import allure
from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage

class FeedPage(BasePage):

    @allure.step("Проверить отображение заголовка «Лента заказов»")
    def is_feed_header_displayed(self):
        return self.find_visible_element(FeedPageLocators.FEED_HEADER).is_displayed()

    @allure.step("Получить счётчик «Выполнено за все время»")
    def get_total_orders_count(self):
        return int(self.get_text(FeedPageLocators.TOTAL_ORDERS_COUNT))

    @allure.step("Получить счётчик «Выполнено за сегодня»")
    def get_today_orders_count(self):
        return int(self.get_text(FeedPageLocators.TODAY_ORDERS_COUNT))

    @allure.step("Получить список заказов в разделе «В работе»")
    def get_in_progress_orders(self):
        self.find_visible_element(FeedPageLocators.IN_PROGRESS_ORDERS)
        elements = self.driver.find_elements(*FeedPageLocators.IN_PROGRESS_ORDERS)
        return [el.text.lstrip("0") for el in elements]
