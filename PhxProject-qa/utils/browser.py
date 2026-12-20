"""Create a new WebDriver session. Selenium Manager handles driver discovery."""

from selenium import webdriver

from config.settings import PAGE_LOAD_SECONDS


def create_driver(browser_name, headless):
    if browser_name == "chrome":
        browser_class = webdriver.Chrome
        options = webdriver.ChromeOptions()
        options.add_argument("--guest")
    elif browser_name == "edge":
        browser_class = webdriver.Edge
        options = webdriver.EdgeOptions()
        options.add_argument("--inprivate")
    elif browser_name == "firefox":
        browser_class = webdriver.Firefox
        options = webdriver.FirefoxOptions()
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    if headless:
        options.add_argument("-headless" if browser_name == "firefox" else "--headless")

    browser = browser_class(options=options)
    try:
        browser.set_window_size(1366, 900)
        browser.set_page_load_timeout(PAGE_LOAD_SECONDS)
    except Exception:
        browser.quit()
        raise
    return browser
