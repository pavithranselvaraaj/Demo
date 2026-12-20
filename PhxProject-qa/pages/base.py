"""Small reusable operations shared by all page objects."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 5)

    def visible(self, element_id):
        return self.wait.until(ec.visibility_of_element_located((By.ID, element_id)))

    def click(self, element_id):
        self.wait.until(ec.element_to_be_clickable((By.ID, element_id))).click()

    def fill(self, element_id, text):
        field = self.visible(element_id)
        field.clear()
        field.send_keys(text)
