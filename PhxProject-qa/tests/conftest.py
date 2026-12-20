"""A fresh browser for each test. No live services or credentials are used."""

import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from pages.scheduling import LoginPage

DEMO = Path(__file__).resolve().parents[1] / "demo" / "index.html"


@pytest.fixture
def login():
    options = webdriver.ChromeOptions()
    if os.getenv("SHOW_BROWSER") != "1":
        options.add_argument("--headless")
    options.add_argument("--window-size=1280,900")
    if os.getenv("CHROME_BINARY"):
        options.binary_location = os.environ["CHROME_BINARY"]
    service = Service(executable_path=os.getenv("CHROMEDRIVER"))
    with webdriver.Chrome(service=service, options=options) as browser:
        browser.get(DEMO.as_uri())
        yield LoginPage(browser)


@pytest.fixture
def profiles(login):
    return login.sign_in().scheduling().open_profiles()
