import pytest

from data import BUN_NAME, COMPLETED_ORDER_COUNTERS
from pages.account_page import AccountPage
from pages.feed_page import FeedPage
from pages.history_page import HistoryPage
from pages.main_page import MainPage


class TestOrderFeed:
    def test_open_order_details(self, driver):
        feed = FeedPage(driver)
        feed.open()
        number = feed.open_first_order()

        assert feed.modal_order_number() == number

    def test_history_order_appears_in_feed(self, driver, logged_in_user, user_order):
        main = MainPage(driver)
        main.go_to_account()
        AccountPage(driver).go_to_history()
        in_history = HistoryPage(driver).has_order(user_order)
        main.go_to_feed()

        assert in_history
        assert FeedPage(driver).has_order(user_order)

    @pytest.mark.parametrize("counter", COMPLETED_ORDER_COUNTERS)
    def test_new_order_increases_completed_counter(self, driver, logged_in_user, counter):
        feed = FeedPage(driver)
        feed.open()
        before = feed.completed_count(counter)
        feed.go_to_constructor()
        main = MainPage(driver)
        main.add_ingredient(BUN_NAME)
        number = main.place_order()
        main.close_modal()
        main.go_to_feed()

        assert feed.has_order(number)
        assert feed.wait_for_count_increase(counter, before) > before

    def test_new_order_appears_in_progress(self, driver, logged_in_user):
        main = MainPage(driver)
        main.add_ingredient(BUN_NAME)
        number = main.place_order()
        main.close_modal()
        main.go_to_feed()

        assert FeedPage(driver).has_order_in_progress(number)
