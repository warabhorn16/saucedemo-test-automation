
import pytest

from playwright.sync_api import expect

from config import (
    INVENTORY_URL,
    CHECKOUT_INFORMATION_URL,
    CHECKOUT_OVERVIEW_URL,
    CHECKOUT_COMPLETE_URL
)

from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from pages.order_review_page import OrderReviewPage
from pages.order_complete_page import OrderCompletePage

from test_data.checkout_data import (
    VALID_FIRST_NAME,
    VALID_LAST_NAME,
    VALID_POSTAL_CODE,
    EMPTY_FIRST_NAME,
    EMPTY_LAST_NAME,
    EMPTY_POSTAL_CODE,
    EXPECTED_PRODUCT_QUANTITY,
    PRODUCT_INFORMATION_COUNT
)

from test_data.products_data import MULTIPLE_PRODUCTS_COUNT


@pytest.mark.checkout
def test_TC_CHECKOUT_001_valid_information_redirects_to_order_review(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    expect(
        checkout_page.checkout_overview_title
    ).to_be_visible()

    expect(products_page.page).to_have_url(
        CHECKOUT_OVERVIEW_URL
    )


@pytest.mark.checkout
def test_TC_CHECKOUT_002_empty_first_name_displays_error(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(EMPTY_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    expect(
        checkout_page.error_message
    ).to_have_text(
        CheckoutPage.FIRST_NAME_REQUIRED_ERROR
    )

    expect(
        checkout_page.checkout_information_title
    ).to_be_visible()

    expect(products_page.page).to_have_url(
        CHECKOUT_INFORMATION_URL
    )


@pytest.mark.checkout
def test_TC_CHECKOUT_003_empty_last_name_displays_error(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(EMPTY_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    expect(
        checkout_page.error_message
    ).to_have_text(
        CheckoutPage.LAST_NAME_REQUIRED_ERROR
    )

    expect(
        checkout_page.checkout_information_title
    ).to_be_visible()

    expect(products_page.page).to_have_url(
        CHECKOUT_INFORMATION_URL
    )


@pytest.mark.checkout
def test_TC_CHECKOUT_004_empty_postal_code_displays_error(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(EMPTY_POSTAL_CODE)

    checkout_page.click_continue()

    expect(
        checkout_page.error_message
    ).to_have_text(
        CheckoutPage.POSTAL_CODE_REQUIRED_ERROR
    )

    expect(
        checkout_page.checkout_information_title
    ).to_be_visible()

    expect(products_page.page).to_have_url(
        CHECKOUT_INFORMATION_URL
    )


@pytest.mark.checkout
def test_TC_CHECKOUT_005_order_review_displays_selected_product(
    products_page
):
    selected_product = products_page.get_product_information(
        PRODUCT_INFORMATION_COUNT
    )[0]

    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    expect(
        checkout_page.checkout_overview_title
    ).to_be_visible()

    order_review_page = OrderReviewPage(products_page.page)

    review_product = order_review_page.get_product_information(
        PRODUCT_INFORMATION_COUNT
    )[0]

    assert selected_product == review_product


@pytest.mark.checkout
def test_TC_CHECKOUT_006_order_review_displays_correct_product_quantity(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    expect(
        checkout_page.checkout_overview_title
    ).to_be_visible()

    order_review_page = OrderReviewPage(products_page.page)

    quantity = order_review_page.get_first_product_quantity()

    assert quantity == EXPECTED_PRODUCT_QUANTITY


@pytest.mark.checkout
def test_TC_CHECKOUT_007_order_review_displays_all_selected_products(
    products_page
):
    selected_products = products_page.get_product_information(
        MULTIPLE_PRODUCTS_COUNT
    )

    products_page.add_multiple_products_to_cart(
        MULTIPLE_PRODUCTS_COUNT
    )

    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    expect(
        checkout_page.checkout_overview_title
    ).to_be_visible()

    order_review_page = OrderReviewPage(products_page.page)

    review_products = order_review_page.get_product_information(
        MULTIPLE_PRODUCTS_COUNT
    )

    assert selected_products == review_products


@pytest.mark.checkout
def test_TC_CHECKOUT_008_order_totals_are_calculated_correctly(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    expect(
        checkout_page.checkout_overview_title
    ).to_be_visible()

    order_review_page = OrderReviewPage(products_page.page)

    totals = order_review_page.get_order_totals()

    assert round(
        totals["item_total"] + totals["tax"],
        2
    ) == totals["total"]


@pytest.mark.checkout
def test_TC_CHECKOUT_009_cancel_checkout_returns_to_products_page(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    expect(
        checkout_page.checkout_overview_title
    ).to_be_visible()

    order_review_page = OrderReviewPage(products_page.page)
    order_review_page.cancel_checkout()

    expect(products_page.page).to_have_url(
        INVENTORY_URL
    )


@pytest.mark.checkout
def test_TC_CHECKOUT_010_finish_button_completes_order(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    expect(
        checkout_page.checkout_overview_title
    ).to_be_visible()

    order_review_page = OrderReviewPage(products_page.page)
    order_review_page.finish_checkout()

    expect(products_page.page).to_have_url(
        CHECKOUT_COMPLETE_URL
    )


@pytest.mark.checkout
def test_TC_CHECKOUT_011_order_completion_displays_thank_you_message(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    order_review_page = OrderReviewPage(products_page.page)
    order_review_page.finish_checkout()

    order_complete_page = OrderCompletePage(products_page.page)

    expect(
        order_complete_page.thank_you_message
    ).to_have_text(
        OrderCompletePage.THANK_YOU_MESSAGE
    )


@pytest.mark.checkout
def test_TC_CHECKOUT_012_cart_is_empty_after_order_completion(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)

    expect(cart_page.cart_title).to_be_visible()

    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    order_review_page = OrderReviewPage(products_page.page)
    order_review_page.finish_checkout()

    order_complete_page = OrderCompletePage(products_page.page)
    order_complete_page.back_home()

    expect(products_page.products_title).to_be_visible()

    products_page.open_cart()

    cart_page = CartPage(products_page.page)

    expect(cart_page.cart_title).to_be_visible()
    expect(cart_page.cart_items).to_have_count(0)

    cart_products = cart_page.get_product_names()

    assert cart_products == []


@pytest.mark.checkout
def test_TC_CHECKOUT_013_cart_badge_is_not_displayed_after_order_completion(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    order_review_page = OrderReviewPage(products_page.page)
    order_review_page.finish_checkout()

    order_complete_page = OrderCompletePage(products_page.page)
    order_complete_page.back_home()

    expect(
        products_page.cart_badge
    ).not_to_be_visible()


@pytest.mark.checkout
def test_TC_CHECKOUT_014_back_home_returns_to_products_page_after_order_completion(
    products_page
):
    products_page.add_product_to_cart()
    products_page.open_cart()

    cart_page = CartPage(products_page.page)
    cart_page.checkout()

    checkout_page = CheckoutPage(products_page.page)

    checkout_page.enter_first_name(VALID_FIRST_NAME)
    checkout_page.enter_last_name(VALID_LAST_NAME)
    checkout_page.enter_postal_code(VALID_POSTAL_CODE)

    checkout_page.click_continue()

    order_review_page = OrderReviewPage(products_page.page)
    order_review_page.finish_checkout()

    order_complete_page = OrderCompletePage(products_page.page)
    order_complete_page.back_home()

    expect(products_page.page).to_have_url(
        INVENTORY_URL
    )
