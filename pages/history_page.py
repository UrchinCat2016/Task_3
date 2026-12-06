import allure
from selenium.webdriver.common.by import By

from locators.pages import HistoryLocators
from pages.base_page import BasePage


class HistoryPage(BasePage):
    @allure.step("Найти собственный заказ в истории: {number}")
    def has_order(self, number):
        locator = (By.XPATH, HistoryLocators.ORDER.format(f"{number:06d}"))
        return self.visible(locator).is_displayed()
