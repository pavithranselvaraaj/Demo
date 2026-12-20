from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.cart_page import CartPage
from pages.store_page import StorePage


class InventoryPage(StorePage):
    SORT = (By.CSS_SELECTOR, '[data-test="product-sort-container"]')
    PRICES = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    CART = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")

    def wait_until_loaded(self):
        self.wait_for_path("/inventory.html")
        self.visible(self.SORT)
        return self

    def sort_by(self, label):
        Select(self.visible(self.SORT)).select_by_visible_text(label)

    def prices(self):
        elements = self.wait.until(EC.visibility_of_all_elements_located(self.PRICES))
        return [Decimal(element.text.removeprefix("$")) for element in elements]

    def add_product(self, slug):
        self.click((By.ID, f"add-to-cart-{slug}"))
        self.visible((By.ID, f"remove-{slug}"))
        self.visible(self.BADGE)

    def open_cart(self):
        self.click(self.CART)
        return CartPage(self.driver).wait_until_loaded()

    def logout(self):
        self.click(self.MENU)
        self.click(self.LOGOUT)
        self.wait_for_path("/")
