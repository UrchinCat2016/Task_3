import allure
from selenium.webdriver.support import expected_conditions as EC

from helpers import Secret
from locators.pages import CommonLocators, LoginLocators, MainLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step("Открыть страницу входа")
    def open(self):
        super().open("/login")
        self.visible(LoginLocators.SUBMIT)

    @allure.step("Войти в тестовый аккаунт")
    def login(self, user):
        self.open()
        self.fill(LoginLocators.EMAIL, user.email)
        self.fill(LoginLocators.PASSWORD, Secret(user.password))
        self.click(LoginLocators.SUBMIT)
        self.wait.until(EC.visibility_of_element_located(MainLocators.PLACE_ORDER))

    @allure.step("Перейти к восстановлению пароля")
    def go_to_recovery(self):
        self.click(LoginLocators.RECOVERY)
        self.wait.until(EC.url_contains("/forgot-password"))

    @allure.step("Проверить страницу входа")
    def is_open(self):
        self.wait.until(EC.url_contains("/login"))
        self.wait.until(EC.invisibility_of_element_located(CommonLocators.LOADER))
        return self.visible(LoginLocators.SUBMIT).text == "Войти"
