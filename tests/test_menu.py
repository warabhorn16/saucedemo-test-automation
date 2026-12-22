
import pytest

from playwright.sync_api import expect

from config import (
    INVENTORY_URL,
    ABOUT_URL,
    LOGIN_URL
)

from pages.menu_page import MenuPage
from pages.login_page import LoginPage
from pages.cart_page import CartPage

from test_data.products_data import (
    EXPECTED_CART_BADGE_AFTER_ADDING_ONE_PRODUCT
)


@pytest.mark.menu
def test_TC_MENU_001_open_side_menu_displays_all_menu_options(
    products_page
):
    menu_page = MenuPage(products_page.page)

    menu_page.open_menu()

    expect(menu_page.all_items_link).to_be_visible()
    expect(menu_page.about_link).to_be_visible()
    expect(menu_page.logout_link).to_be_visible()
    expect(menu_page.reset_app_state_link).to_be_visible()


@pytest.mark.menu
def test_TC_MENU_002_all_items_navigates_to_products_page(
    products_page
):
    menu_page = MenuPage(products_page.page)

    menu_page.open_menu()
    menu_page.click_all_items()

    expect(products_page.products_title).to_be_visible()
    expect(products_page.product_items.first).to_be_visible()

    expect(products_page.page).to_have_url(
        INVENTORY_URL
    )


@pytest.mark.menu
def test_TC_MENU_003_about_navigates_to_about_page(
    products_page
):
    menu_page = MenuPage(products_page.page)

    menu_page.open_menu()
    menu_page.click_about()

    expect(products_page.page).to_have_url(
        ABOUT_URL
    )


@pytest.mark.menu
def test_TC_MENU_004_logout_returns_user_to_login_page(
    products_page
):
    menu_page = MenuPage(products_page.page)

    menu_page.open_menu()
    menu_page.click_logout()

    login_page = LoginPage(products_page.page)

    expect(login_page.username_input).to_be_visible()
    expect(login_page.password_input).to_be_visible()
    expect(login_page.login_button).to_be_visible()

    expect(products_page.page).to_have_url(
        LOGIN_URL
    )


@pytest.mark.menu
def test_TC_MENU_005_reset_app_state_clears_cart_items_and_badge(
    products_page
):
    products_page.add_product_to_cart()

    expect(products_page.cart_badge).to_have_text(
        EXPECTED_CART_BADGE_AFTER_ADDING_ONE_PRODUCT
    )

    menu_page = MenuPage(products_page.page)

    menu_page.open_menu()
    menu_page.click_reset_app_state()

    expect(products_page.cart_badge).not_to_be_visible()

    products_page.open_cart()

    cart_page = CartPage(products_page.page)

    expect(cart_page.cart_items).to_have_count(0)