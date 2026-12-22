
from playwright.sync_api import Page, Locator

from pages.base_page import BasePage


class ProductDetailPage(BasePage):

    # Button Names
    ADD_TO_CART_BUTTON = "Add to cart"
    REMOVE_BUTTON = "Remove"

    # Selectors
    DETAILS_CONTAINER_SELECTOR = ".inventory_details_container"
    PRODUCT_NAME_SELECTOR = '[data-test="inventory-item-name"]'
    PRODUCT_DESCRIPTION_SELECTOR = '[data-test="inventory-item-desc"]'
    PRODUCT_PRICE_SELECTOR = '[data-test="inventory-item-price"]'
    PRODUCT_IMAGE_SELECTOR = ".inventory_details_img"
    BACK_TO_PRODUCTS_SELECTOR = '[data-test="back-to-products"]'

    def __init__(self, page: Page):
        super().__init__(page)

        # Product Details Locators
        self.details_container = page.locator(
            self.DETAILS_CONTAINER_SELECTOR
        )

        self.product_name = self.details_container.locator(
            self.PRODUCT_NAME_SELECTOR
        )

        self.product_description = self.details_container.locator(
            self.PRODUCT_DESCRIPTION_SELECTOR
        )

        self.product_price = self.details_container.locator(
            self.PRODUCT_PRICE_SELECTOR
        )

        self.product_image = self.details_container.locator(
            self.PRODUCT_IMAGE_SELECTOR
        )

        # Cart Locators
        self.add_to_cart_button = self.details_container.get_by_role(
            "button",
            name=self.ADD_TO_CART_BUTTON
        )

        self.remove_button = self.details_container.get_by_role(
            "button",
            name=self.REMOVE_BUTTON
        )

        # Navigation Locators
        self.back_to_products_button = page.locator(
            self.BACK_TO_PRODUCTS_SELECTOR
        )

    # Product Information

    def get_product_name(self) -> str:
        return self.get_text(self.product_name)

    def get_product_description(self) -> str:
        return self.get_text(self.product_description)

    def get_product_price(self) -> str:
        return self.get_text(self.product_price)

    def get_product_image(self) -> Locator:
        return self.product_image

    # Cart Actions

    def add_to_cart(self) -> None:
        self.click(self.add_to_cart_button)

    def remove_from_cart(self) -> None:
        self.click(self.remove_button)

    # Navigation

    def back_to_products(self) -> None:
        self.click(self.back_to_products_button)
