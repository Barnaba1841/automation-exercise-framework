from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.login_page import LoginPage
from utils.config_reader import BASE_URL


class HomePage(BasePage):

    # ==========================
    # Locators
    # ==========================

    SIGNUP_LOGIN_LINK = (
        By.CSS_SELECTOR,
        "a[href='/login']"
    )

    # ==========================
    # Constructor
    # ==========================

    def __init__(self, driver):
        super().__init__(driver)

    # ==========================
    # Navigation
    # ==========================

    def open_home_page(self):
        self.driver.get(BASE_URL)

    def go_to_login_page(self):
        self.click(self.SIGNUP_LOGIN_LINK)
        return LoginPage(self.driver)

    # ==========================
    # Validation
    # ==========================

    def get_page_title(self):
        return self.get_title()