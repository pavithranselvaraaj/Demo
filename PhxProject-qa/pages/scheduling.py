"""Login, workspace selection, shadow navigation and client profiles."""

from selenium.common.exceptions import NoSuchShadowRootException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

from pages.base import BasePage


class LoginPage(BasePage):
    def submit(self, alias):
        self.fill("alias", alias)
        self.click_on_submit()

    def click_on_submit(self):
        self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "#access button"))).click()

    def sign_in(self, alias="tester"):
        self.submit(alias)
        self.visible("products")
        return ProductPage(self.driver)


class ProductPage(BasePage):
    def scheduling(self):
        self.click("schedule")
        self.visible("workspace")
        return ScheduleMenu(self.driver)


class ScheduleMenu(BasePage):
    def _click_item(self, selector):
        def ready(driver):
            try:
                host = driver.find_element(By.CSS_SELECTOR, "schedule-menu")
                item = host.shadow_root.find_element(By.CSS_SELECTOR, selector)
                return item if item.is_displayed() and item.is_enabled() else False
            except (NoSuchShadowRootException, StaleElementReferenceException):
                return False

        self.wait.until(ready).click()

    def open_profiles(self):
        self._click_item("#clients")
        self._click_item("#profiles")
        self.visible("query")
        return ClientProfiles(self.driver)


class ClientProfiles(BasePage):
    def search(self, text):
        self.fill("query", text)
        return self.visible("status").text

    def result_ids(self):
        buttons = self.driver.find_elements(By.CSS_SELECTOR, "#results button")
        return [button.get_dom_attribute("data-client") for button in buttons]

    def select(self, client_id):
        # A surname may identify multiple records. Match the exact ID.
        buttons = self.driver.find_elements(By.CSS_SELECTOR, "#results button")
        matches = [b for b in buttons if b.get_dom_attribute("data-client") == client_id]
        if len(matches) != 1:
            raise ValueError(f"Expected one result for {client_id}, found {len(matches)}")
        matches[0].click()
        self.visible("profile")
        return self.visible("name").text, self.visible("client-id").text

    def profile_visible(self):
        return self.driver.find_element(By.ID, "profile").is_displayed()
