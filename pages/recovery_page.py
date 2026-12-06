import allure
from selenium.webdriver.support import expected_conditions as EC

from locators.pages import CommonLocators, RecoveryLocators, ResetLocators
from pages.base_page import BasePage


class RecoveryPage(BasePage):
    @allure.step("Открыть восстановление пароля")
    def open(self):
        super().open("/forgot-password")
        self.visible(RecoveryLocators.SUBMIT)

    @allure.step("Запросить восстановление пароля")
    def recover(self, email):
        self.fill(RecoveryLocators.EMAIL, email)
        self.click(RecoveryLocators.SUBMIT)
        self.wait.until(EC.url_contains("/reset-password"))
        self.visible(ResetLocators.PASSWORD)
        self.wait.until(EC.invisibility_of_element_located(CommonLocators.LOADER))

    @allure.step("Проверить страницу восстановления")
    def is_open(self):
        return self.current_path() == "/forgot-password" and self.visible(RecoveryLocators.SUBMIT).text == "Восстановить"
