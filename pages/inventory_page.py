import re
from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page_title = page.get_by_test_id("title")
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_link = page.get_by_test_id("logout-sidebar-link")

    def expect_loaded(self):
        expect(self.page).to_have_url(re.compile(r".*/inventory\.html"))
        expect(self.page_title).to_have_text("Products")

    def logout(self):
        self.menu_button.click()
        expect(self.logout_link).to_be_visible()
        self.logout_link.click()

    def expect_logged_out(self):
        expect(self.page).to_have_url(re.compile(r".*/$"))
        expect(self.page.get_by_test_id("login-button")).to_be_visible()
