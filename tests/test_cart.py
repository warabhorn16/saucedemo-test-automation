
import pytest

from playwright.sync_api import expect

from config import INVENTORY_URL, CHECKOUT_INFORMATION_URL

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

from test_data.products_data import MULTIPLE_PRODUCTS_COUNT


@pytest.mark.cart
def test_TC_CART_001_remove_product_from_cart(
    products_page
):
    product_name = products_page.add_product_to_cart()

    products_page.open_cart()

    cart_page = CartPage(products_page.page)

    expect(cart_page.cart_items).to_have_count(1)

    cart_page.remove_product()

    expect(cart_page.cart_items).to_have_count(0)

    cart_product_names = cart_page.get_product_names()

    assert product_name not in cart_product_names


@pytest.mark.cart
def test_TC_CART_002_cart_is_empty_after_removing_all_products(
    products_page
):
    products_page.add_multiple_products_to_cart(
        MULTIPLE_PRODUCTS_COUNT
    )

    products_page.open_cart()

    cart_page = CartPage(products_page.page)

    expect(cart_page.cart_items).to_have_count(
        MULTIPLE_PRODUCTS_COUNT
    )

    cart_page.remove_all_products()

    expect(cart_page.cart_items).to_have_count(0)

    cart_product_names = cart_page.get_product_names()

    assert cart_product_names == []


@pytest.mark.cart
def test_TC_CART_003_continue_shopping_returns_to_products_page(
    products_page
):
    products_page.open_cart()

    cart_page = CartPage(products_page.page)

    cart_page.continue_shopping()

    expect(products_page.products_title).to_be_visible()

    expect(products_page.page).to_have_url(
        INVENTORY_URL
    )


@pytest.mark.cart
def test_TC_CART_004_checkout_button_navigates_to_checkout_information_page(
    products_page
):
    products_page.add_product_to_cart()

    products_page.open_cart()

    cart_page = CartPage(products_page.page)

    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    expect(
        checkout_page.checkout_information_title
    ).to_be_visible()

    expect(products_page.page).to_have_url(
        CHECKOUT_INFORMATION_URL
    )


@pytest.mark.cart
def test_TC_CART_005_cart_items_persist_when_navigating_between_pages(
    products_page
):
    product_name = products_page.add_product_to_cart()

    products_page.open_cart()

    cart_page = CartPage(products_page.page)

    expect(cart_page.cart_items).to_have_count(1)

    cart_page.continue_shopping()

    expect(products_page.products_title).to_be_visible()

    products_page.open_cart()

    cart_page = CartPage(products_page.page)

    expect(cart_page.cart_items).to_have_count(1)

    cart_product_names = cart_page.get_product_names()

    assert product_name in cart_product_names
