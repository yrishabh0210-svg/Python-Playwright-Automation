import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright):
    # SauceDemo uses "data-test" instead of Playwright's default "data-testid".
    # This must run before any browser context is created.
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def login_page(page) -> LoginPage:
    login = LoginPage(page)
    login.open()
    return login


@pytest.fixture
def inventory_page(page) -> InventoryPage:
    return InventoryPage(page)
