from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    CONSTRUCTOR_HEADER = (By.XPATH, "//h1[text()='Соберите бургер']")

    FIRST_BUN = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient__')])[1]")
    FIRST_BUN_COUNTER = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient__')])[1]//p[contains(@class, 'counter_counter__num__')]")
    BASKET_CONSTRUCTOR = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list__')]")

    INGREDIENT_DETAILS_HEADER = (By.XPATH, "//h2[text()='Детали ингредиента']")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened__')]//button[contains(@class, 'Modal_modal__close__')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__')]")

    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_IN_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened__')]//h2[contains(@class, 'Modal_modal__title_shadow__')]")
