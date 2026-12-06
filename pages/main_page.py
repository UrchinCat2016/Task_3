import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from locators.pages import CommonLocators, MainLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Открыть конструктор")
    def open(self):
        super().open("/")
        self.visible(MainLocators.TITLE)
        self.wait.until(EC.invisibility_of_element_located(CommonLocators.LOADER))

    @allure.step("Проверить страницу конструктора")
    def is_open(self):
        return self.current_path() == "/" and self.visible(MainLocators.TITLE).text == "Соберите бургер"

    @allure.step("Получить счётчик ингредиента: {name}")
    def ingredient_count(self, name):
        card = self.visible((By.XPATH, MainLocators.INGREDIENT.format(name)))
        return int(card.find_element(*MainLocators.COUNTER).text)

    @allure.step("Добавить ингредиент в конструктор: {name}")
    def add_ingredient(self, name):
        before = self.ingredient_count(name)
        source = self.visible((By.XPATH, MainLocators.INGREDIENT.format(name)))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'})", source)
        target = self.visible(MainLocators.BASKET)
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
        self.wait.until(lambda driver: self.ingredient_count(name) > before)

    @allure.step("Открыть детали ингредиента: {name}")
    def open_ingredient(self, name):
        self.click((By.XPATH, MainLocators.INGREDIENT.format(name)))
        self.visible(CommonLocators.MODAL)

    @allure.step("Получить детали ингредиента")
    def ingredient_details(self):
        return self.visible(CommonLocators.MODAL).text

    @allure.step("Оформить заказ и получить номер")
    def place_order(self):
        self.click(MainLocators.PLACE_ORDER)
        self.wait.until(lambda driver: self.visible(MainLocators.ORDER_NUMBER).text.strip().isdigit()
                        and int(self.visible(MainLocators.ORDER_NUMBER).text) not in [0, 9999])
        return int(self.visible(MainLocators.ORDER_NUMBER).text)
