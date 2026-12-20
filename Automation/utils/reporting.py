"""Create per-worker logs and attach a screenshot before the browser closes."""

import base64
import logging
import os
import re
from uuid import uuid4

import pytest
import pytest_html

from config.settings import REPORT_DIR

log = logging.getLogger(__name__)


def pytest_configure(config):
    worker = os.getenv("PYTEST_XDIST_WORKER", "main")
    logs = REPORT_DIR / "logs"
    logs.mkdir(parents=True, exist_ok=True)
    config.option.log_file = str(logs / f"{worker}.log")


def pytest_html_report_title(report):
    report.title = "SauceDemo UI test results"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when not in ("setup", "call") or not report.failed:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return  # No working browser was created.

    try:
        directory = REPORT_DIR / "screenshots"
        directory.mkdir(parents=True, exist_ok=True)
        test_id = re.sub(r"[^a-zA-Z0-9_-]+", "_", item.name)[:80]
        path = directory / f"{test_id}_{uuid4().hex[:10]}.png"
        image = browser.get_screenshot_as_png()
        path.write_bytes(image)
        log.error("Failure screenshot saved to %s", path.name)

        # Embed the image so it remains visible when the HTML file is moved.
        encoded = base64.b64encode(image).decode("ascii")
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.png(encoded, name="Browser at failure"))
        report.extras = extras
    except Exception:
        log.exception("Could not capture screenshot for %s", item.name)
