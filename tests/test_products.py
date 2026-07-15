import pytest

from pages.home_page import HomePage
from test_data.search_data import SearchData


class TestProducts:

    @pytest.mark.smoke
    @pytest.mark.products
    def test_open_products_page(self, driver):

        home_page = HomePage(driver)

        home_page.open()

        products_page = home_page.go_to_products_page()

        assert products_page.is_products_page_displayed()
        assert products_page.get_product_count() > 0

    @pytest.mark.products
    def test_search_existing_product(self, driver):
        home_page = HomePage(driver)
        home_page.open()
        products_page = home_page.go_to_products_page()

        products_page.search_product(SearchData.VALID_PRODUCT)

        assert products_page.is_product_displayed(SearchData.VALID_PRODUCT)

    @pytest.mark.products
    def test_search_non_existing_product(self, driver):
        home_page = HomePage(driver)

        home_page.open()

        products_page = home_page.go_to_products_page()

        products_page.search_product(
            SearchData.INVALID_PRODUCT
        )

        assert products_page.get_product_count() == 0


class TestProductDetails:

    @pytest.mark.products
    def test_view_product_details(self, driver):
        home_page = HomePage(driver)

        home_page.open()

        products_page = home_page.go_to_products_page()

        product_details_page = products_page.view_product(0)

        assert (
            product_details_page
            .is_product_details_page_displayed()
        )