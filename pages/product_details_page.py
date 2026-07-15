from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductDetailsPage(BasePage):

    # ==========================
    # Locators
    # ==========================

    PRODUCT_INFORMATION = (
        By.XPATH,
        "//div[@class='product-information']"
    )

    # ==========================
    # Constructor
    # ==========================

    def __init__(self, driver):
        super().__init__(driver)

    # ==========================
    # Validation Methods
    # ==========================

    def is_product_details_page_displayed(self):
        return self.is_element_visible(
            self.PRODUCT_INFORMATION
        )