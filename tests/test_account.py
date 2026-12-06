from pages.account_page import AccountPage
from pages.history_page import HistoryPage
from pages.login_page import LoginPage
from pages.main_page import MainPage


class TestAccount:
    def test_open_account(self, driver, logged_in_user):
        MainPage(driver).go_to_account()

        assert AccountPage(driver).profile_email() == logged_in_user.email

    def test_open_order_history(self, driver, logged_in_user, user_order):
        MainPage(driver).go_to_account()
        AccountPage(driver).go_to_history()

        assert HistoryPage(driver).current_path() == "/account/order-history"
        assert HistoryPage(driver).has_order(user_order)

    def test_logout(self, driver, logged_in_user):
        MainPage(driver).go_to_account()
        AccountPage(driver).logout()

        assert LoginPage(driver).is_open()
