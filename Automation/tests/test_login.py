import pytest

pytestmark = pytest.mark.regression


# conftest.py supplies one user per row through pytest_generate_tests.
@pytest.mark.login_cases
def test_login(login_page, user):
    if user["outcome"] == "success":
        products = login_page.sign_in(user["username"], user["password"])
        assert products.heading() == user["expected"]
        assert products.path == "/inventory.html"
    else:
        login_page.submit(user["username"], user["password"])
        assert login_page.error_message() == user["expected"]
        assert login_page.login_form_visible()


def test_logout(inventory, login_page):
    inventory.logout()
    assert login_page.login_form_visible()
    assert login_page.path == "/"
