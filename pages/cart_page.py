
from playwright.sync_api import Page

from pages.base_page import BasePage


class CartPage(BasePage):

    # Page Text
    CART_TITLE = "Your Cart"

    # Button Names
    REMOVE_BUTTON = "Remove"
    CONTINUE_SHOPPING_BUTTON = "Continue Shopping"
    CHECKOUT_BUTTON = "Checkout"

    # Selectors
    CART_ITEM_SELECTOR = ".cart_item"
    PRODUCT_NAME_SELECTOR = '[data-test="inventory-item-name"]'

    def __init__(self, page: Page):
        super().__init__(page)

        # Cart Locators
        self.cart_title = page.get_by_text(
            self.CART_TITLE,
            exact=True
        )

        self.cart_items = page.locator(
            self.CART_ITEM_SELECTOR
        )

        self.cart_product_names = self.cart_items.locator(
            self.PRODUCT_NAME_SELECTOR
        )

        self.remove_buttons = self.cart_items.get_by_role(
            "button",
            name=self.REMOVE_BUTTON
        )

        # Navigation Locators
        self.continue_shopping_button = page.get_by_role(
            "button",
            name=self.CONTINUE_SHOPPING_BUTTON
        )

        self.checkout_button = page.get_by_role(
            "button",
            name=self.CHECKOUT_BUTTON
        )

    # Cart Information

    def get_product_names(self) -> list[str]:
        return self.cart_product_names.all_text_contents()

    # Cart Actions

    def remove_product(self) -> None:
        self.click(self.remove_buttons.first)

    def remove_all_products(self) -> None:
        while self.remove_buttons.count() > 0:
            self.click(self.remove_buttons.first)

    # Navigation

    def continue_shopping(self) -> None:
        self.click(self.continue_shopping_button)

    def checkout(self) -> None:
        self.click(self.checkout_button)
