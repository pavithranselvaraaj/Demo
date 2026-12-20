"""Pytest discovers this file automatically. Tests ask for fixtures by name."""

import logging
import os

import pytest

from config.settings import DEFAULT_BROWSER
from pages.login_page import LoginPage
from utils.browser import create_driver
from utils.cases import load_login_cases, load_shopping

pytest_plugins = ["utils.reporting"]
log = logging.getLogger(__name__)


def pytest_addoption(parser):
    group = parser.getgroup("SauceDemo")
    group.addoption("--browser", choices=["chrome", "firefox", "edge"], default=DEFAULT_BROWSER)
    group.addoption("--headless", action="store_true", default=os.getenv("HEADLESS") == "1")

    group.addoption(
        "--data-source",
        choices=["json", "excel", "both"],
        default="json",
        help="Read JSON, Excel or both sets of cases (default: json).",
    )


@pytest.fixture(scope="function")
def driver(request):
    """One browser per test, including each parametrized case."""
    name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    log.info("Start %s in %s (headless=%s)", request.node.name, name, headless)
    browser = create_driver(name, headless)
    try:
        yield browser
    finally:
        browser.quit()
        log.info("Closed browser for %s", request.node.name)


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@pytest.fixture(scope="session")
def valid_user(data_source):
    for user in load_login_cases(data_source):
        if user["id"] == "valid_login" and user["outcome"] == "success":
            return user
    pytest.fail(f"Provide a valid_login row with outcome success in {data_source}.")


@pytest.fixture
def inventory(login_page, valid_user):
    """Start a shopping test signed in, without depending on another test."""
    return login_page.sign_in(valid_user["username"], valid_user["password"])


@pytest.fixture
def shopping(data_source):
    return load_shopping(data_source)


@pytest.fixture
def cart_with_product(inventory, shopping):
    inventory.add_product(shopping["product"]["slug"])
    return inventory.open_cart()


def pytest_generate_tests(metafunc):
    """Parametrize at collection time, when the command-line choice is available."""
    selected = metafunc.config.getoption("--data-source")
    sources = ["json", "excel"] if selected == "both" else [selected]

    if metafunc.definition.get_closest_marker("login_cases"):
        cases = []
        for source in sources:
            for row in load_login_cases(source):
                marks = []
                if row["id"] == "valid_login":
                    marks.append(pytest.mark.smoke)
                if row["outcome"] == "error":
                    marks.append(pytest.mark.negative)
                case_id = f"{source}-{row['id']}"
                cases.append(pytest.param(row, id=case_id, marks=marks))
        metafunc.parametrize("user", cases)
    elif "data_source" in metafunc.fixturenames:
        # A shopping test uses one source for both its login and order data.
        metafunc.parametrize("data_source", sources, scope="session")
