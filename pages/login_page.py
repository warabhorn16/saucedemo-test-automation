
from playwright.sync_api import Page

from config import (
    LOGIN_URL as CONFIG_LOGIN_URL,
    INVENTORY_URL as CONFIG_INVENTORY_URL
)
from pages.base_page import BasePage


class LoginPage(BasePage):

    # URLs
    LOGIN_URL = CONFIG_LOGIN_URL
    INVENTORY_URL = CONFIG_INVENTORY_URL

    # Button Names
    LOGIN_BUTTON = "Login"

    # Error Messages
    INVALID_CREDENTIALS_ERROR = (
        "Username and password do not match any user in this service"
    )
    EMPTY_USERNAME_ERROR = "Username is required"
    EMPTY_PASSWORD_ERROR = "Password is required"
    LOCKED_OUT_ERROR = "Sorry, this user has been locked out."

    # Selectors
    USERNAME_INPUT_SELECTOR = "#user-name"
    PASSWORD_INPUT_SELECTOR = "#password"
    ERROR_MESSAGE_SELECTOR = '[data-test="error"]'

    def __init__(self, page: Page):
        super().__init__(page)

        # Login Form Locators
        self.username_input = page.locator(
            self.USERNAME_INPUT_SELECTOR
        )

        self.password_input = page.locator(
            self.PASSWORD_INPUT_SELECTOR
        )

        self.login_button = page.get_by_role(
            "button",
            name=self.LOGIN_BUTTON
        )

        self.error_message = page.locator(
            self.ERROR_MESSAGE_SELECTOR
        )

    # Login Actions

    def enter_username(self, username: str) -> None:
        self.fill(self.username_input, username)

    def enter_password(self, password: str) -> None:
        self.fill(self.password_input, password)

    def click_login(self) -> None:
        self.click(self.login_button)

    def login(self, username: str, password: str) -> None:
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
