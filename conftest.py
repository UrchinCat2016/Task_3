import allure
import pytest

from api import StellarApi
from data import BROWSERS
from helpers import BrowserFactory, make_user
from pages.base_page import BasePage
from pages.login_page import LoginPage


@pytest.fixture(params=BROWSERS)
def driver(request):
    browser = BrowserFactory.create(request.param)
    yield browser
    browser.quit()


@pytest.fixture
def api():
    client = StellarApi()
    yield client
    client.cleanup()


@pytest.fixture
def registered_user(api):
    user = make_user()
    api.register(user).raise_for_status()
    if not user.access_token:
        raise RuntimeError("Регистрация не вернула токен")
    return user


@pytest.fixture
def logged_in_user(driver, registered_user):
    LoginPage(driver).login(registered_user)
    return registered_user


@pytest.fixture
def user_order(api, registered_user):
    response = api.get_ingredients()
    response.raise_for_status()
    ingredients = response.json()["data"]
    bun = next(item["_id"] for item in ingredients if item["type"] == "bun")
    order = api.create_order([bun], registered_user)
    order.raise_for_status()
    return order.json()["order"]["number"]


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    browser = item.funcargs.get("driver")
    if report.when == "call" and browser is not None:
        allure.attach(BasePage(browser).screenshot(), "Экран после проверки", allure.attachment_type.PNG)
