import pytest

from data import PASSWORD_TOGGLE_CLICKS, RESET_PASSWORD_SAMPLE
from pages.login_page import LoginPage
from pages.recovery_page import RecoveryPage
from pages.reset_page import ResetPage


class TestPasswordRecovery:
    def test_open_recovery_from_login(self, driver):
        login = LoginPage(driver)
        login.open()
        login.go_to_recovery()

        assert RecoveryPage(driver).is_open()

    def test_recover_by_email(self, driver, registered_user):
        recovery = RecoveryPage(driver)
        recovery.open()
        recovery.recover(registered_user.email)

        assert ResetPage(driver).is_open()

    @pytest.mark.parametrize("clicks", PASSWORD_TOGGLE_CLICKS)
    def test_password_toggle_highlights_field(self, driver, registered_user, clicks):
        recovery = RecoveryPage(driver)
        recovery.open()
        recovery.recover(registered_user.email)
        reset = ResetPage(driver)
        reset.enter_password(RESET_PASSWORD_SAMPLE)
        for _ in range(clicks):
            reset.toggle_password()

        assert reset.password_is_active()
