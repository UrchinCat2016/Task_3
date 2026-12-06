from data import BUN_NAME, FILLING_NAME, INGREDIENT_DETAILS_TITLE
from pages.feed_page import FeedPage
from pages.main_page import MainPage


class TestMain:
    def test_open_constructor(self, driver):
        feed = FeedPage(driver)
        feed.open()
        feed.go_to_constructor()

        assert MainPage(driver).is_open()

    def test_open_order_feed(self, driver):
        main = MainPage(driver)
        main.open()
        main.go_to_feed()

        assert FeedPage(driver).is_open()

    def test_open_ingredient_details(self, driver):
        main = MainPage(driver)
        main.open()
        main.open_ingredient(BUN_NAME)
        details = main.ingredient_details()

        assert INGREDIENT_DETAILS_TITLE in details
        assert BUN_NAME in details

    def test_close_ingredient_details(self, driver):
        main = MainPage(driver)
        main.open()
        main.open_ingredient(BUN_NAME)
        main.close_modal()

        assert main.modal_is_closed()

    def test_ingredient_counter_increases(self, driver):
        main = MainPage(driver)
        main.open()
        before = main.ingredient_count(FILLING_NAME)
        main.add_ingredient(FILLING_NAME)

        assert main.ingredient_count(FILLING_NAME) == before + 1

    def test_logged_in_user_creates_order(self, driver, logged_in_user):
        main = MainPage(driver)
        main.add_ingredient(BUN_NAME)
        number = main.place_order()
        main.close_modal()
        main.go_to_feed()

        assert FeedPage(driver).has_order(number)
