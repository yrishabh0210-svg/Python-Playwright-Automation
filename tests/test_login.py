import pytest
from test_data.login_data import VALID_USER, NEGATIVE_LOGIN_CASES


@pytest.mark.smoke
@pytest.mark.regression
def test_valid_login(login_page, inventory_page):
    login_page.login(VALID_USER["username"], VALID_USER["password"])
    inventory_page.expect_loaded()


@pytest.mark.negative
@pytest.mark.regression
@pytest.mark.parametrize("username, password, expected_error",[case[:3] for case in NEGATIVE_LOGIN_CASES],ids=[case[3] for case in NEGATIVE_LOGIN_CASES],)
def test_invalid_login(login_page, username, password, expected_error):
    login_page.login(username, password)
    login_page.expect_error(expected_error)

@pytest.mark.smoke
@pytest.mark.regression
def test_logout(login_page, inventory_page):
    login_page.login(VALID_USER["username"], VALID_USER["password"])
    inventory_page.expect_loaded()

    inventory_page.logout()
    inventory_page.expect_logged_out()