from decimal import Decimal

from selenium.webdriver.common.by import By

from pages.checkout_page import CheckoutPage
from pages.store_page import StorePage


class CartPage(StorePage):
    LIST = (By.CSS_SELECTOR, '[data-test="cart-list"]')
    NAME = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    PRICE = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    CHECKOUT = (By.ID, "checkout")

    def wait_until_loaded(self):
        self.wait_for_path("/cart.html")
        self.visible(self.LIST)
        return self

    def item_names(self):
        return [item.text for item in self.driver.find_elements(*self.NAME)]

    def first_price(self):
        return Decimal(self.text(self.PRICE).removeprefix("$"))

    def remove_product(self, slug):
        remove = (By.ID, f"remove-{slug}")
        self.click(remove)
        self.wait.until(lambda driver: not driver.find_elements(*remove))

    def start_checkout(self):
        self.click(self.CHECKOUT)
        return CheckoutPage(self.driver).wait_until_loaded()
