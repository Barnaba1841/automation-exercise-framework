import pytest

from pages.home_page import HomePage


@pytest.mark.smoke
def test_home_page_title(driver):

    home_page = HomePage(driver)

    home_page.open()

    assert home_page.get_page_title() == "Automation Exercise"