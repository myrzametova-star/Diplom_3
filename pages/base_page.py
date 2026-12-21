from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_url(self, url):
        self.driver.get(url)

    def get_current_url(self):
        return self.driver.current_url

    def wait_for_url_contains(self, text):
        return self.wait.until(EC.url_contains(text))

    def wait_for_url_to_be(self, url):
        return self.wait.until(EC.url_to_be(url))

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def find_visible_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)

    def input_text(self, locator, text):
        element = self.find_visible_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find_visible_element(locator).text

    def wait_for_invisibility(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    def wait_for_text_change(self, locator, old_text):
        self.wait.until(lambda d: d.find_element(*locator).text != old_text)

    def drag_and_drop_html5(self, source_locator, target_locator):
        source = self.find_visible_element(source_locator)
        target = self.find_visible_element(target_locator)
        js_script = """
        function createEvent(typeOfEvent) {
            var event = document.createEvent("CustomEvent");
            event.initCustomEvent(typeOfEvent, true, true, null);
            event.dataTransfer = {
                data: {},
                setData: function (key, value) { this.data[key] = value; },
                getData: function (key) { return this.data[key]; }
            };
            return event;
        }
        function dispatchEvent(element, event, transferData) {
            if (transferData !== undefined) { event.dataTransfer = transferData; }
            if (element.dispatchEvent) { element.dispatchEvent(event); }
            else if (element.fireEvent) { element.fireEvent("on" + event.type, event); }
        }
        var dragStartEvent = createEvent('dragstart');
        dispatchEvent(arguments[0], dragStartEvent);
        var dropEvent = createEvent('drop');
        dispatchEvent(arguments[1], dropEvent, dragStartEvent.dataTransfer);
        var dragEndEvent = createEvent('dragend');
        dispatchEvent(arguments[0], dragEndEvent, dragStartEvent.dataTransfer);
        """
        self.driver.execute_script(js_script, source, target)

