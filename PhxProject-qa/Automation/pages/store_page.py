"""The shop header is shared by the inventory, cart and checkout pages."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class StorePage(BasePage):
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    BADGE = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')

    def heading(self):
        return self.text(self.TITLE)

    def cart_count(self):
        badges = self.driver.find_elements(*self.BADGE)
        return int(badges[0].text) if badges else 0
