from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.config_reader import BASE_URL


class HomePage(BasePage):

    # ==========================
    # Locators
    # ==========================

    SIGNUP_LOGIN_LINK = (
        By.CSS_SELECTOR,
        "a[href='/login']"
    )
    PRODUCTS_LINK = (
        By.CSS_SELECTOR,
        "a[href='/products']"
    )

    # ==========================
    # Constructor
    # ==========================

    def __init__(self, driver):
        super().__init__(driver)

    # ==========================
    # Navigation
    # ==========================

    def open(self):
        self.driver.get(BASE_URL)

    def go_to_login_page(self):
        self.click(self.SIGNUP_LOGIN_LINK)

        from pages.login_page import LoginPage

        return LoginPage(self.driver)

    def go_to_products_page(self):
        self.click(self.PRODUCTS_LINK)

        from pages.products_page import ProductsPage

        return ProductsPage(self.driver)

    # ==========================
    # Validation
    # ==========================

    def get_page_title(self):
        return self.get_title()