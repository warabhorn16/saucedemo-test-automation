
from playwright.sync_api import Page, Locator

from pages.base_page import BasePage


class ProductsPage(BasePage):

    # Page Text
    PRODUCTS_TITLE = "Products"

    # Sort Options
    SORT_NAME_ASCENDING = "az"
    SORT_NAME_DESCENDING = "za"
    SORT_PRICE_ASCENDING = "lohi"
    SORT_PRICE_DESCENDING = "hilo"

    # Button Names
    ADD_TO_CART_BUTTON = "Add to cart"
    REMOVE_BUTTON = "Remove"

    # Selectors
    PRODUCT_ITEM_SELECTOR = ".inventory_item"
    PRODUCT_NAME_SELECTOR = '[data-test="inventory-item-name"]'
    PRODUCT_DESCRIPTION_SELECTOR = '[data-test="inventory-item-desc"]'
    PRODUCT_PRICE_SELECTOR = '[data-test="inventory-item-price"]'
    PRODUCT_IMAGE_SELECTOR = ".inventory_item_img img"
    SORT_DROPDOWN_SELECTOR = '[data-test="product-sort-container"]'
    ADD_TO_CART_BUTTON_SELECTOR = '[data-test^="add-to-cart-"]'
    REMOVE_BUTTON_SELECTOR = '[data-test^="remove-"]'
    CART_LINK_SELECTOR = '[data-test="shopping-cart-link"]'
    CART_BADGE_SELECTOR = '[data-test="shopping-cart-badge"]'

    def __init__(self, page: Page):
        super().__init__(page)

        # Product Locators
        self.products_title = page.get_by_text(
            self.PRODUCTS_TITLE,
            exact=True
        )

        self.product_items = page.locator(
            self.PRODUCT_ITEM_SELECTOR
        )

        self.product_names = page.locator(
            self.PRODUCT_NAME_SELECTOR
        )

        self.product_descriptions = page.locator(
            self.PRODUCT_DESCRIPTION_SELECTOR
        )

        self.product_prices = page.locator(
            self.PRODUCT_PRICE_SELECTOR
        )

        self.product_images = page.locator(
            self.PRODUCT_IMAGE_SELECTOR
        )

        # Sorting Locators
        self.sort_dropdown = page.locator(
            self.SORT_DROPDOWN_SELECTOR
        )

        # Cart Locators
        self.add_to_cart_buttons = page.locator(
            self.ADD_TO_CART_BUTTON_SELECTOR
        )

        self.remove_buttons = page.locator(
            self.REMOVE_BUTTON_SELECTOR
        )

        self.cart_link = page.locator(
            self.CART_LINK_SELECTOR
        )

        self.cart_badge = page.locator(
            self.CART_BADGE_SELECTOR
        )

    # Sorting Products

    def sort_by_name_ascending(self) -> None:
        self.sort_dropdown.select_option(
            self.SORT_NAME_ASCENDING
        )

    def sort_by_name_descending(self) -> None:
        self.sort_dropdown.select_option(
            self.SORT_NAME_DESCENDING
        )

    def sort_by_price_ascending(self) -> None:
        self.sort_dropdown.select_option(
            self.SORT_PRICE_ASCENDING
        )

    def sort_by_price_descending(self) -> None:
        self.sort_dropdown.select_option(
            self.SORT_PRICE_DESCENDING
        )

    # Product Information

    def get_product_name(self, product: Locator) -> str:
        return self.get_text(
            product.locator(self.PRODUCT_NAME_SELECTOR)
        )

    def get_product_description(self, product: Locator) -> str:
        return self.get_text(
            product.locator(self.PRODUCT_DESCRIPTION_SELECTOR)
        )

    def get_product_price(self, product: Locator) -> str:
        return self.get_text(
            product.locator(self.PRODUCT_PRICE_SELECTOR)
        )

    def get_product_information(
        self,
        count: int
    ) -> list[dict[str, str]]:

        selected_products = []
        products = self.product_items.all()

        for product in products[:count]:

            selected_products.append({
                "name": self.get_product_name(product),
                "description": self.get_product_description(product),
                "price": self.get_product_price(product)
            })

        return selected_products

    # Cart Actions

    def add_product_to_cart(self) -> str:
        product = self.product_items.first

        product_name = self.get_product_name(product)

        add_button = product.get_by_role(
            "button",
            name=self.ADD_TO_CART_BUTTON
        )

        self.click(add_button)

        return product_name

    def add_multiple_products_to_cart(
        self,
        count: int
    ) -> list[str]:

        selected_product_names = []
        products = self.product_items.all()

        for product in products[:count]:

            product_name = self.get_product_name(product)

            add_button = product.get_by_role(
                "button",
                name=self.ADD_TO_CART_BUTTON
            )

            self.click(add_button)

            selected_product_names.append(product_name)

        return selected_product_names

    def add_product_and_get_remove_button(self) -> Locator:
        product = self.product_items.first

        add_button = product.get_by_role(
            "button",
            name=self.ADD_TO_CART_BUTTON
        )

        self.click(add_button)

        return product.get_by_role(
            "button",
            name=self.REMOVE_BUTTON
        )

    def remove_product_from_cart(self) -> str:
        product = self.product_items.first

        product_name = self.get_product_name(product)

        remove_button = product.get_by_role(
            "button",
            name=self.REMOVE_BUTTON
        )

        self.click(remove_button)

        add_button = product.get_by_role(
            "button",
            name=self.ADD_TO_CART_BUTTON
        )

        add_button.wait_for(state="visible")

        return product_name

    # Navigation

    def open_cart(self) -> None:
        self.click(self.cart_link)

    def open_product_detail(self) -> str:
        product = self.product_items.first

        product_name = self.get_product_name(product)

        product_name_locator = product.locator(
            self.PRODUCT_NAME_SELECTOR
        )

        self.click(product_name_locator)

        return product_name
