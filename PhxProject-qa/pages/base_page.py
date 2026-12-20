"""Selenium operations shared by all page objects."""

from urllib.parse import urlsplit

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import WAIT_SECONDS


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, WAIT_SECONDS)

    def visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator), f"Not visible: {locator}"
        )

    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator), f"Not clickable: {locator}"
        )
        element.click()

    def fill(self, locator, value):
        field = self.visible(locator)
        field.clear()
        field.send_keys(value)

    def text(self, locator):
        return self.visible(locator).text

    def wait_for_path(self, path):
        self.wait.until(
            lambda driver: urlsplit(driver.current_url).path == path,
            f"Expected page path {path}",
        )

    @property
    def path(self):
        return urlsplit(self.driver.current_url).path
