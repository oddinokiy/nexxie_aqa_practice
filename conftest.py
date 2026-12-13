from pathlib import Path

import allure
import pytest
from playwright.sync_api import Error as PlaywrightError


PROJECT_ROOT = Path(__file__).resolve().parent
AUTH_STATE = PROJECT_ROOT / "auth" / "user.json"


def pytest_addoption(parser):
    parser.addoption(
        "--live-sandbox",
        action="store_true",
        help="Allow browser tests to access the external Nx sandbox.",
    )


def pytest_runtest_setup(item):
    if (
        "page" in item.fixturenames
        and not item.get_closest_marker("browser_smoke")
        and not item.config.getoption("--live-sandbox")
    ):
        pytest.skip("External browser tests require --live-sandbox")


@pytest.fixture
def page(request, new_context):
    """Use pytest-playwright contexts so browser traces include these tests."""
    if request.node.get_closest_marker("no_auth"):
        return new_context().new_page()

    if not AUTH_STATE.exists():
        pytest.fail(
            "Missing auth/user.json. Create a saved session as described in README.md."
        )
    return new_context(storage_state=str(AUTH_STATE)).new_page()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a full-page screenshot to Allure when a test fails."""
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed or "page" not in item.fixturenames:
        return

    page = item.funcargs.get("page")
    if page is None:
        return

    try:
        screenshot = page.screenshot(full_page=True, timeout=3000)
    except PlaywrightError:
        return

    allure.attach(
        screenshot,
        name="screenshot_on_failure",
        attachment_type=allure.attachment_type.PNG,
    )
