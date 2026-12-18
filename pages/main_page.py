import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

class MainPage(BasePage):

    @allure.step("Кликнуть на кнопку «Конструктор»")
    def click_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Кликнуть на кнопку «Лента Заказов»")
    def click_order_feed(self):
        self.click_element(MainPageLocators.FEED_BUTTON)

    @allure.step("Проверить отображение заголовка конструктора")
    def is_constructor_displayed(self):
        return self.find_visible_element(MainPageLocators.CONSTRUCTOR_HEADER).is_displayed()

    @allure.step("Кликнуть на первый ингредиент")
    def click_first_ingredient(self):
        self.click_element(MainPageLocators.FIRST_BUN)

    @allure.step("Проверить отображение окна «Детали ингредиента»")
    def is_ingredient_modal_displayed(self):
        return self.find_visible_element(MainPageLocators.INGREDIENT_DETAILS_HEADER).is_displayed()

    @allure.step("Закрыть модальное окно кликом по крестику")
    def close_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_for_invisibility(MainPageLocators.MODAL_OVERLAY)

    @allure.step("Проверить, что модальное окно закрыто")
    def is_ingredient_modal_closed(self):
        self.wait_for_invisibility(MainPageLocators.INGREDIENT_DETAILS_HEADER)
        return True

    @allure.step("Получить значение счётчика первого ингредиента")
    def get_ingredient_counter(self):
        return int(self.get_text(MainPageLocators.FIRST_BUN_COUNTER))

    @allure.step("Перетащить ингредиент в конструктор")
    def add_bun_to_order(self):
        self.drag_and_drop_html5(MainPageLocators.FIRST_BUN, MainPageLocators.BASKET_CONSTRUCTOR)

    @allure.step("Оформить заказ и получить его номер")
    def create_order_and_get_number(self):
        self.add_bun_to_order()
        self.click_element(MainPageLocators.ORDER_BUTTON)
        self.find_visible_element(MainPageLocators.ORDER_NUMBER_IN_MODAL)
        self.wait.until(lambda d: d.find_element(*MainPageLocators.ORDER_NUMBER_IN_MODAL).text.strip() not in ("", "9999"))
        order_number = self.get_text(MainPageLocators.ORDER_NUMBER_IN_MODAL).strip()
        self.close_modal()
        return order_number

