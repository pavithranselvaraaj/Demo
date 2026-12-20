from selenium.webdriver.common.by import By

from config.settings import BASE_URL
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, '[data-test="error"]')

    def open(self):
        self.driver.get(BASE_URL)
        self.visible(self.USERNAME)
        return self

    def submit(self, username, password):
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click(self.LOGIN)

    def sign_in(self, username, password):
        """Use when a successful login is expected."""
        self.submit(username, password)
        return InventoryPage(self.driver).wait_until_loaded()

    def error_message(self):
        return self.text(self.ERROR)

    def login_form_visible(self):
        return self.visible(self.LOGIN).is_displayed()
