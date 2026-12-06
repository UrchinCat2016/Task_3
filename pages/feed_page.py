import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from locators.pages import FeedLocators
from pages.base_page import BasePage


class FeedPage(BasePage):
    @allure.step("Открыть ленту заказов")
    def open(self):
        super().open("/feed")
        self.visible(FeedLocators.TITLE)

    @allure.step("Проверить страницу ленты")
    def is_open(self):
        return self.current_path() == "/feed" and self.visible(FeedLocators.TITLE).text == "Лента заказов"

    @allure.step("Открыть первый заказ из ленты")
    def open_first_order(self):
        order = self.visible(FeedLocators.ORDERS)
        number = int(order.find_element(By.CSS_SELECTOR, "p").text.lstrip("#"))
        order.click()
        self.visible(FeedLocators.MODAL_NUMBER)
        return number

    @allure.step("Получить номер заказа в деталях")
    def modal_order_number(self):
        return int(self.visible(FeedLocators.MODAL_NUMBER).text.lstrip("#"))

    @allure.step("Найти заказ в ленте: {number}")
    def has_order(self, number):
        return self.visible((By.XPATH, FeedLocators.ORDER.format(f"{number:06d}"))).is_displayed()

    @allure.step("Получить счётчик выполненных заказов: {counter}")
    def completed_count(self, counter):
        locator = FeedLocators.COUNTERS[counter]
        self.wait.until(lambda driver: self.visible(locator).text.isdigit())
        return int(self.visible(locator).text)

    @allure.step("Дождаться увеличения счётчика: {counter}")
    def wait_for_count_increase(self, counter, previous):
        self.wait.until(lambda driver: self.completed_count(counter) > previous)
        return self.completed_count(counter)

    @allure.step("Проверить номер в колонке В работе: {number}")
    def has_order_in_progress(self, number):
        try:
            self.wait.until(lambda driver: f"{number:06d}" in self.visible(FeedLocators.IN_PROGRESS).text.splitlines())
            return True
        except TimeoutException:
            return False
