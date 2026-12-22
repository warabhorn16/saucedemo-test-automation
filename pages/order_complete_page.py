
from playwright.sync_api import Page

from pages.base_page import BasePage


class OrderCompletePage(BasePage):

    # Page Text
    THANK_YOU_MESSAGE = "Thank you for your order!"

    # Button Names
    BACK_HOME_BUTTON = "Back Home"

    def __init__(self, page: Page):
        super().__init__(page)

        # Order Complete Locators
        self.thank_you_message = page.get_by_text(
            self.THANK_YOU_MESSAGE,
            exact=True
        )

        self.back_home_button = page.get_by_role(
            "button",
            name=self.BACK_HOME_BUTTON
        )

    # Navigation

    def back_home(self) -> None:
        self.click(self.back_home_button)
