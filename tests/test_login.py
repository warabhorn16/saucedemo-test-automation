
import pytest

from playwright.sync_api import expect

from test_data.login_data import (
    VALID_USERNAME,
    VALID_PASSWORD,
    INVALID_USERNAME,
    INVALID_PASSWORD,
    EMPTY_USERNAME,
    EMPTY_PASSWORD,
    LOCKED_USERNAME
)


@pytest.mark.login
def test_TC_LOGIN_001_valid_credentials_redirect_to_inventory(
    page, login_page
):
    login_page.login(
        VALID_USERNAME,
        VALID_PASSWORD
    )

    expect(page).to_have_url(
        login_page.INVENTORY_URL
    )


@pytest.mark.login
def test_TC_LOGIN_002_invalid_username_displays_error(
    login_page
):
    login_page.login(
        INVALID_USERNAME,
        VALID_PASSWORD
    )

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        login_page.INVALID_CREDENTIALS_ERROR
    )


@pytest.mark.login
def test_TC_LOGIN_003_invalid_password_displays_error(
    login_page
):
    login_page.login(
        VALID_USERNAME,
        INVALID_PASSWORD
    )

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        login_page.INVALID_CREDENTIALS_ERROR
    )


@pytest.mark.login
def test_TC_LOGIN_004_invalid_username_and_password_display_error(
    login_page
):
    login_page.login(
        INVALID_USERNAME,
        INVALID_PASSWORD
    )

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        login_page.INVALID_CREDENTIALS_ERROR
    )


@pytest.mark.login
def test_TC_LOGIN_005_empty_username_displays_error(
    login_page
):
    login_page.login(
        EMPTY_USERNAME,
        VALID_PASSWORD
    )

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        login_page.EMPTY_USERNAME_ERROR
    )


@pytest.mark.login
def test_TC_LOGIN_006_empty_password_displays_error(
    login_page
):
    login_page.login(
        VALID_USERNAME,
        EMPTY_PASSWORD
    )

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        login_page.EMPTY_PASSWORD_ERROR
    )


@pytest.mark.login
def test_TC_LOGIN_007_empty_credentials_display_username_error(
    login_page
):
    login_page.login(
        EMPTY_USERNAME,
        EMPTY_PASSWORD
    )

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        login_page.EMPTY_USERNAME_ERROR
    )


@pytest.mark.login
def test_TC_LOGIN_008_locked_out_user_displays_error(
    login_page
):
    login_page.login(
        LOCKED_USERNAME,
        VALID_PASSWORD
    )

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        login_page.LOCKED_OUT_ERROR
    )


@pytest.mark.login
def test_TC_LOGIN_009_failed_login_remains_on_login_page(
    page, login_page
):
    login_page.login(
        INVALID_USERNAME,
        INVALID_PASSWORD
    )

    expect(login_page.error_message).to_be_visible()

    expect(login_page.error_message).to_contain_text(
        login_page.INVALID_CREDENTIALS_ERROR
    )

    expect(page).to_have_url(
        login_page.LOGIN_URL
    )
