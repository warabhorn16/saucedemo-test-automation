
from playwright.sync_api import Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):

    # Page Text
    CHECKOUT_INFORMATION_TITLE = "Checkout: Your Information"
    CHECKOUT_OVERVIEW_TITLE = "Checkout: Overview"

    # Button Names
    CONTINUE_BUTTON = "Continue"

    # Error Messages
    FIRST_NAME_REQUIRED_ERROR = "Error: First Name is required"
    LAST_NAME_REQUIRED_ERROR = "Error: Last Name is required"
    POSTAL_CODE_REQUIRED_ERROR = "Error: Postal Code is required"

    # Selectors
    FIRST_NAME_INPUT_SELECTOR = '[data-test="firstName"]'
    LAST_NAME_INPUT_SELECTOR = '[data-test="lastName"]'
    POSTAL_CODE_INPUT_SELECTOR = '[data-test="postalCode"]'
    ERROR_MESSAGE_SELECTOR = '[data-test="error"]'
    PAGE_TITLE_SELECTOR = '[data-test="title"]'

    def __init__(self, page: Page):
        super().__init__(page)

        # Checkout Form Locators
        self.first_name_input = page.locator(
            self.FIRST_NAME_INPUT_SELECTOR
        )

        self.last_name_input = page.locator(
            self.LAST_NAME_INPUT_SELECTOR
        )

        self.postal_code_input = page.locator(
            self.POSTAL_CODE_INPUT_SELECTOR
        )

        self.continue_button = page.get_by_role(
            "button",
            name=self.CONTINUE_BUTTON
        )

        # Page Locators
        self.checkout_information_title = page.get_by_text(
            self.CHECKOUT_INFORMATION_TITLE,
            exact=True
        )

        self.checkout_overview_title = page.get_by_text(
            self.CHECKOUT_OVERVIEW_TITLE,
            exact=True
        )

        self.error_message = page.locator(
            self.ERROR_MESSAGE_SELECTOR
        )

    # Checkout Information Actions

    def enter_first_name(self, first_name: str) -> None:
        self.fill(
            self.first_name_input,
            first_name
        )

    def enter_last_name(self, last_name: str) -> None:
        self.fill(
            self.last_name_input,
            last_name
        )

    def enter_postal_code(self, postal_code: str) -> None:
        self.fill(
            self.postal_code_input,
            postal_code
        )

    # Navigation

    def click_continue(self) -> None:
        self.click(self.continue_button)

        self.page.wait_for_function(
            """
            ({overview_title, title_selector, error_selector}) => {
                const overview = Array.from(
                    document.querySelectorAll(title_selector)
                ).some(
                    element =>
                        element.textContent.trim() === overview_title
                );

                const error = document.querySelector(error_selector);

                const errorVisible = error
                    && error.textContent.trim() !== ""
                    && getComputedStyle(error).display !== "none"
                    && getComputedStyle(error).visibility !== "hidden";

                return overview || errorVisible;
            }
            """,
            arg={
                "overview_title": self.CHECKOUT_OVERVIEW_TITLE,
                "title_selector": self.PAGE_TITLE_SELECTOR,
                "error_selector": self.ERROR_MESSAGE_SELECTOR
            }
        )
