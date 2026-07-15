from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductsPage(BasePage):

    # ==========================
    # Locators
    # ==========================

    PRODUCTS_TITLE = (
        By.XPATH,
        "//h2[text()='All Products']"
    )
    PRODUCT_CARDS = (
        By.CSS_SELECTOR,
        ".single-products"
    )
    SEARCH_INPUT = (
        By.ID,
        "search_product"
    )

    SEARCH_BUTTON = (
        By.ID,
        "submit_search"
    )
    PRODUCT_NAMES = (
        By.CSS_SELECTOR,
        ".productinfo p"
    )
    VIEW_PRODUCT_LINKS = (
        By.CSS_SELECTOR,
        "a[href*='product_details']"
    )

    # ==========================
    # Constructor
    # ==========================

    def __init__(self, driver):
        super().__init__(driver)

    # ==========================
    # Navigation
    # ==========================
    def view_product(self, index):
        product_links = self.find_all(
            self.VIEW_PRODUCT_LINKS
        )

        if index < 0 or index >= len(product_links):
            raise IndexError(
                f"Product index {index} is out of range."
            )

        product_links[index].click()

        from pages.product_details_page import ProductDetailsPage

        return ProductDetailsPage(self.driver)



    # ==========================
    # Actions
    # ==========================

    def search_product(self, product_name):
        self.enter_text(
            self.SEARCH_INPUT,
            product_name
        )

        self.click(self.SEARCH_BUTTON)

    # ==========================
    # Validations
    # ==========================

    def is_products_page_displayed(self):
        return self.is_element_visible(self.PRODUCTS_TITLE)

    def get_product_count(self):
        return len(self.find_all(self.PRODUCT_CARDS))

    def get_product_names(self):
        product_elements = self.find_all(self.PRODUCT_NAMES)

        return [product.text for product in product_elements]

    def is_product_displayed(self, product_name):
        product_names = self.get_product_names()

        return any(
            product_name.lower() in name.lower()
            for name in product_names
        )