import allure
from selenium.webdriver.support import expected_conditions as EC

from locators.pages import AccountLocators
from pages.base_page import BasePage


class AccountPage(BasePage):
    @allure.step("Получить почту в профиле")
    def profile_email(self):
        self.wait.until(EC.url_contains("/account/profile"))
        return self.visible(AccountLocators.EMAIL).get_attribute("value")

    @allure.step("Перейти в историю заказов")
    def go_to_history(self):
        self.click(AccountLocators.HISTORY)
        self.wait.until(EC.url_contains("/account/order-history"))

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.click(AccountLocators.LOGOUT)
        self.wait.until(EC.url_contains("/login"))
