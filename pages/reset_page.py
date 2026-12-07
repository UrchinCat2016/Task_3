import allure

from helpers import Secret
from locators.pages import ResetLocators
from pages.base_page import BasePage


class ResetPage(BasePage):
    @allure.step("Ввести пример нового пароля")
    def enter_password(self, password):
        self.fill(ResetLocators.PASSWORD, Secret(password))

    @allure.step("Нажать показать или скрыть пароль")
    def toggle_password(self):
        self.click(ResetLocators.SHOW_PASSWORD)
        self.wait.until(lambda driver: self.password_is_active())

    @allure.step("Проверить форму сброса пароля")
    def is_open(self):
        return self.current_path() == "/reset-password" and self.visible(ResetLocators.SUBMIT).text == "Сохранить"

    @allure.step("Проверить фокус и подсветку поля пароля")
    def password_is_active(self):
        classes = self.visible(ResetLocators.PASSWORD_CONTAINER).get_attribute("class")
        return "input_status_active" in classes and self.is_focused(ResetLocators.PASSWORD)
