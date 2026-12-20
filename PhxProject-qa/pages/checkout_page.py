"""The customer information step of the demo checkout."""

from selenium.webdriver.common.by import By

from pages.overview_page import OverviewPage
from pages.store_page import StorePage


class CheckoutPage(StorePage):
    FIRST = (By.ID, "first-name")
    LAST = (By.ID, "last-name")
    POSTAL = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    ERROR = (By.CSS_SELECTOR, '[data-test="error"]')

    def wait_until_loaded(self):
        self.wait_for_path("/checkout-step-one.html")
        self.visible(self.FIRST)
        return self

    def submit(self, first_name, last_name, postal_code):
        self.fill(self.FIRST, first_name)
        self.fill(self.LAST, last_name)
        self.fill(self.POSTAL, postal_code)
        self.click(self.CONTINUE)

    def continue_to_overview(self, customer):
        self.submit(customer["first_name"], customer["last_name"], customer["postal_code"])
        return OverviewPage(self.driver).wait_until_loaded()

    def error_message(self):
        return self.text(self.ERROR)
