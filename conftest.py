import pytest

from pages.home_page import HomePage
from utils.driver_factory import DriverFactory


@pytest.fixture(scope="function")
def driver():
    driver = DriverFactory.create_driver()

    yield driver

    driver.quit()

@pytest.fixture
def login_page(driver):

    home_page = HomePage(driver)

    home_page.open()

    return home_page.go_to_login_page()