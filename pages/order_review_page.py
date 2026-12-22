
from playwright.sync_api import Page

from pages.base_page import BasePage


class OrderReviewPage(BasePage):

    # Button Names
    CANCEL_BUTTON = "Cancel"
    FINISH_BUTTON = "Finish"

    # Currency
    CURRENCY_SYMBOL = "$"

    # Selectors
    PRODUCT_ITEM_SELECTOR = ".cart_item"
    PRODUCT_NAME_SELECTOR = '[data-test="inventory-item-name"]'
    PRODUCT_DESCRIPTION_SELECTOR = '[data-test="inventory-item-desc"]'
    PRODUCT_PRICE_SELECTOR = '[data-test="inventory-item-price"]'
    PRODUCT_QUANTITY_SELECTOR = '[data-test="item-quantity"]'

    ITEM_TOTAL_SELECTOR = '[data-test="subtotal-label"]'
    TAX_SELECTOR = '[data-test="tax-label"]'
    TOTAL_SELECTOR = '[data-test="total-label"]'

    def __init__(self, page: Page):
        super().__init__(page)

        # Product Locators
        self.product_items = page.locator(
            self.PRODUCT_ITEM_SELECTOR
        )

        self.product_names = self.product_items.locator(
            self.PRODUCT_NAME_SELECTOR
        )

        self.product_descriptions = self.product_items.locator(
            self.PRODUCT_DESCRIPTION_SELECTOR
        )

        self.product_prices = self.product_items.locator(
            self.PRODUCT_PRICE_SELECTOR
        )

        self.product_quantities = self.product_items.locator(
            self.PRODUCT_QUANTITY_SELECTOR
        )

        # Order Summary Locators
        self.item_total = page.locator(
            self.ITEM_TOTAL_SELECTOR
        )

        self.tax = page.locator(
            self.TAX_SELECTOR
        )

        self.total = page.locator(
            self.TOTAL_SELECTOR
        )

        # Checkout Locators
        self.cancel_button = page.get_by_role(
            "button",
            name=self.CANCEL_BUTTON
        )

        self.finish_button = page.get_by_role(
            "button",
            name=self.FINISH_BUTTON
        )

    # Checkout Actions

    def cancel_checkout(self) -> None:
        self.click(self.cancel_button)

    def finish_checkout(self) -> None:
        self.click(self.finish_button)

    # Product Information

    def get_product_information(
        self,
        count: int
    ) -> list[dict[str, str]]:

        review_products = []
        products = self.product_items.all()

        for product in products[:count]:

            product_name = product.locator(
                self.PRODUCT_NAME_SELECTOR
            ).inner_text()

            product_description = product.locator(
                self.PRODUCT_DESCRIPTION_SELECTOR
            ).inner_text()

            product_price = product.locator(
                self.PRODUCT_PRICE_SELECTOR
            ).inner_text()

            review_products.append({
                "name": product_name,
                "description": product_description,
                "price": product_price
            })

        return review_products

    def get_first_product_quantity(self) -> str:
        return self.product_quantities.first.inner_text()

    # Order Totals

    def get_order_totals(self) -> dict[str, float]:

        item_total_text = self.get_text(self.item_total)
        tax_text = self.get_text(self.tax)
        total_text = self.get_text(self.total)

        item_total = float(
            item_total_text.replace(
                self.CURRENCY_SYMBOL,
                ""
            ).split()[-1]
        )

        tax = float(
            tax_text.replace(
                self.CURRENCY_SYMBOL,
                ""
            ).split()[-1]
        )

        total = float(
            total_text.replace(
                self.CURRENCY_SYMBOL,
                ""
            ).split()[-1]
        )

        return {
            "item_total": item_total,
            "tax": tax,
            "total": total
        }
