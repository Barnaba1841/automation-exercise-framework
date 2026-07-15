from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):

    # ==========================
    # Locators
    # ==========================

    LOGIN_EMAIL_INPUT = (
        By.CSS_SELECTOR,
        "[data-qa='login-email']"
    )

    LOGIN_PASSWORD_INPUT = (
        By.CSS_SELECTOR,
        "[data-qa='login-password']"
    )

    LOGIN_BUTTON = (
        By.CSS_SELECTOR,
        "[data-qa='login-button']"
    )

    LOGGED_IN_LABEL = (
        By.XPATH,
        "//a[contains(., 'Logged in as')]"
    )

    LOGOUT_LINK = (
        By.CSS_SELECTOR,
        "a[href='/logout']"
    )
    LOGIN_ERROR_MESSAGE = (
        By.XPATH,
        "//div[@class='login-form']//form/p"
    )

    # ==========================
    # Constructor
    # ==========================

    def __init__(self, driver):
        super().__init__(driver)

    # ==========================
    # Actions
    # ==========================

    def enter_email(self, email):
        self.enter_text(self.LOGIN_EMAIL_INPUT, email)

    def enter_password(self, password):
        self.enter_text(self.LOGIN_PASSWORD_INPUT, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    # ==========================
    # Validations
    # ==========================

    def is_logged_in(self):
        return self.is_element_visible(self.LOGGED_IN_LABEL)

    def get_logged_in_text(self):
        return self.get_text(self.LOGGED_IN_LABEL)

    def get_login_error_message(self):
        return self.get_text(self.LOGIN_ERROR_MESSAGE)

    def is_login_form_displayed(self):
        return self.is_element_visible(self.LOGIN_EMAIL_INPUT)

    # ==========================
    # Navigation
    # ==========================

    def logout(self):
        self.click(self.LOGOUT_LINK)