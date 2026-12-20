from decimal import Decimal

from selenium.webdriver.common.by import By

from pages.confirmation_page import ConfirmationPage
from pages.store_page import StorePage


class OverviewPage(StorePage):
    ITEM = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    SUBTOTAL = (By.CSS_SELECTOR, '[data-test="subtotal-label"]')
    TAX = (By.CSS_SELECTOR, '[data-test="tax-label"]')
    TOTAL = (By.CSS_SELECTOR, '[data-test="total-label"]')
    FINISH = (By.ID, "finish")

    def wait_until_loaded(self):
        self.wait_for_path("/checkout-step-two.html")
        self.visible(self.FINISH)
        return self

    def item_name(self):
        return self.text(self.ITEM)

    def _amount(self, locator):
        # Example displayed text: Item total: $29.99
        return Decimal(self.text(locator).split("$")[-1])

    def subtotal(self):
        return self._amount(self.SUBTOTAL)

    def tax(self):
        return self._amount(self.TAX)

    def total(self):
        return self._amount(self.TOTAL)

    def finish(self):
        self.click(self.FINISH)
        return ConfirmationPage(self.driver).wait_until_loaded()
