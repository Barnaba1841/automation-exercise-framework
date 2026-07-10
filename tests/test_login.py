import pytest

from pages.home_page import HomePage
from test_data.users import TestUser


class TestLogin:

    @pytest.mark.smoke
    @pytest.mark.login
    def test_valid_login(self, driver):

        home_page = HomePage(driver)

        home_page.open_home_page()

        login_page = home_page.go_to_login_page()

        login_page.login(
            TestUser.VALID_EMAIL,
            TestUser.VALID_PASSWORD
        )

        assert "Barnaba" in login_page.get_logged_in_text()