import pytest

from test_data.credentials import (ValidUser, InvalidUser)


class TestLogin:

    @pytest.mark.smoke
    @pytest.mark.login
    def test_valid_login(self, login_page):

        login_page.login(
            ValidUser.EMAIL,
            ValidUser.PASSWORD
        )

        assert login_page.get_logged_in_text() == "Logged in as YourName"

    @pytest.mark.login
    def test_invalid_login(self, login_page):

        login_page.login(
            InvalidUser.EMAIL,
            InvalidUser.PASSWORD
        )

        assert (
                login_page.get_login_error_message()
                == "Your email or password is incorrect!"
        )

    @pytest.mark.smoke
    @pytest.mark.login
    def test_logout(self, login_page):

        login_page.login(
            ValidUser.EMAIL,
            ValidUser.PASSWORD
        )

        login_page.logout()

        assert login_page.is_login_form_displayed()