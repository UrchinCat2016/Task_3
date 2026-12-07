from dataclasses import dataclass, field
from uuid import uuid4

import allure
from selenium import webdriver


@dataclass
class Secret:
    value: str = field(repr=False)


@dataclass
class User:
    email: str
    name: str
    password: str = field(repr=False)
    access_token: str = field(default="", repr=False)

    @allure.step("Подготовить данные пользователя")
    def payload(self):
        return {"email": self.email, "name": self.name, "password": self.password}


@allure.step("Сгенерировать уникального тестового пользователя")
def make_user():
    unique = uuid4().hex
    return User(f"sprint8-{unique}@example.com", f"Test {unique[:8]}", uuid4().hex)


class BrowserFactory:
    @staticmethod
    @allure.step("Открыть браузер: {browser_name}")
    def create(browser_name):
        if browser_name == "chrome":
            options = webdriver.ChromeOptions()
            options.add_argument("--remote-debugging-pipe")
            driver = webdriver.Chrome(options=options)
        elif browser_name == "firefox":
            driver = webdriver.Firefox()
        else:
            raise ValueError(f"Неизвестный браузер: {browser_name}")
        driver.set_window_size(1440, 1000)
        return driver
