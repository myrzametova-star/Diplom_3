from selenium.webdriver.common.by import By

class FeedPageLocators:
    FEED_HEADER = (By.XPATH, "//h1[text()='Лента заказов']")
    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    IN_PROGRESS_ORDERS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__')]/li[contains(@class, 'text_type_digits-default')]")
