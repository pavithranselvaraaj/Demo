from selenium.webdriver.common.by import By

from pages.store_page import StorePage


class ConfirmationPage(StorePage):
    MESSAGE = (By.CSS_SELECTOR, '[data-test="complete-header"]')

    def wait_until_loaded(self):
        self.wait_for_path("/checkout-complete.html")
        self.visible(self.MESSAGE)
        return self

    def message(self):
        return self.text(self.MESSAGE)
