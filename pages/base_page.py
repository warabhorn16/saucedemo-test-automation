
from playwright.sync_api import Page, Locator


class BasePage:

    def __init__(self, page: Page):
        self.page = page

    def click(self, locator: Locator) -> None:
        locator.click()

    def fill(self, locator: Locator, value: str) -> None:
        locator.fill(value)

    def get_text(self, locator: Locator) -> str:
        return locator.inner_text()

    def navigate(self, url: str) -> None:
        self.page.goto(url)
