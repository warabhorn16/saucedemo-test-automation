
from playwright.sync_api import Page

from pages.base_page import BasePage


class MenuPage(BasePage):

    # Button Names
    MENU_BUTTON = "Open Menu"

    # Menu Links
    ALL_ITEMS_LINK = "All Items"
    ABOUT_LINK = "About"
    LOGOUT_LINK = "Logout"
    RESET_APP_STATE_LINK = "Reset App State"

    def __init__(self, page: Page):
        super().__init__(page)

        # Menu Locators
        self.menu_button = page.get_by_role(
            "button",
            name=self.MENU_BUTTON
        )

        self.all_items_link = page.get_by_text(
            self.ALL_ITEMS_LINK,
            exact=True
        )

        self.about_link = page.get_by_text(
            self.ABOUT_LINK,
            exact=True
        )

        self.logout_link = page.get_by_text(
            self.LOGOUT_LINK,
            exact=True
        )

        self.reset_app_state_link = page.get_by_text(
            self.RESET_APP_STATE_LINK,
            exact=True
        )

    # Menu Actions

    def open_menu(self) -> None:
        self.click(self.menu_button)

    def click_all_items(self) -> None:
        self.click(self.all_items_link)

    def click_about(self) -> None:
        self.click(self.about_link)

    def click_logout(self) -> None:
        self.click(self.logout_link)

    def click_reset_app_state(self) -> None:
        self.click(self.reset_app_state_link)
