from urllib.parse import urlsplit

import allure
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.pages import CommonLocators
from urls import BASE_URL


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20, ignored_exceptions=(StaleElementReferenceException,))

    @allure.step("Открыть страницу: {path}")
    def open(self, path):
        self.driver.get(BASE_URL + path)
        self.wait.until(EC.url_to_be(BASE_URL + path))

    @allure.step("Дождаться элемента")
    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Нажать элемент")
    def click(self, locator):
        def unobstructed(driver):
            element = EC.element_to_be_clickable(locator)(driver)
            if not element:
                return False
            driver.execute_script("arguments[0].scrollIntoView({block:'center'})", element)
            available = driver.execute_script("""
                const element = arguments[0], rect = element.getBoundingClientRect();
                const hit = document.elementFromPoint(rect.x + rect.width / 2, rect.y + rect.height / 2);
                return hit === element || element.contains(hit);
            """, element)
            return element if available else False
        self.wait.until(unobstructed).click()

    @allure.step("Заполнить поле")
    def fill(self, locator, value):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(getattr(value, "value", value))

    @allure.step("Перетащить элемент")
    def drag_and_drop(self, source_locator, target_locator):
        source = self.visible(source_locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'})", source)
        target = self.visible(target_locator)
        self.driver.execute_script("""
            const [source, target] = arguments, data = new DataTransfer();
            const send = (element, type) => {
                const rect = element.getBoundingClientRect();
                element.dispatchEvent(new DragEvent(type, {
                    bubbles: true, cancelable: true, dataTransfer: data,
                    clientX: rect.x + rect.width / 2,
                    clientY: rect.y + rect.height / 2
                }));
            };
            send(source, 'dragstart');
            send(target, 'dragenter');
            send(target, 'dragover');
            send(target, 'drop');
            send(source, 'dragend');
        """, source, target)

    @allure.step("Проверить фокус элемента")
    def is_focused(self, locator):
        return self.driver.switch_to.active_element == self.visible(locator)

    def screenshot(self):
        return self.driver.get_screenshot_as_png()

    @allure.step("Перейти в конструктор")
    def go_to_constructor(self):
        self.click(CommonLocators.CONSTRUCTOR)

    @allure.step("Перейти в ленту заказов")
    def go_to_feed(self):
        self.click(CommonLocators.FEED)

    @allure.step("Перейти в личный кабинет")
    def go_to_account(self):
        self.click(CommonLocators.ACCOUNT)

    @allure.step("Получить путь текущей страницы")
    def current_path(self):
        return urlsplit(self.driver.current_url).path

    @allure.step("Закрыть всплывающее окно")
    def close_modal(self):
        modal = self.visible(CommonLocators.MODAL)
        self.click(CommonLocators.CLOSE_MODAL)
        self.wait.until(EC.invisibility_of_element(modal))

    @allure.step("Проверить, что всплывающее окно закрыто")
    def modal_is_closed(self):
        return not any(element.is_displayed() for element in self.driver.find_elements(*CommonLocators.MODAL_PANELS))
