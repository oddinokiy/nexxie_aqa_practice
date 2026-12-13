import pytest
from playwright.sync_api import Page, expect

from pages.profile_page import assert_profile_settings_navigation


pytestmark = [pytest.mark.browser_smoke, pytest.mark.no_auth]


def test_profile_navigation_on_browser_fixture(page: Page):
    page.route(
        "https://dashboard.test/",
        lambda route: route.fulfill(
            content_type="text/html",
            body=(
                '<a class="profile-area" href="#/session/my/edit-profile">'
                "Profile settings</a>"
            ),
        ),
    )
    assert_profile_settings_navigation(page, "https://dashboard.test")


def test_clean_context_has_no_session_cookie(page: Page, new_context):
    signed_in = new_context(
        storage_state={
            "cookies": [
                {"name": "session", "value": "fixture", "domain": "dashboard.test", "path": "/"}
            ],
            "origins": [],
        }
    )
    assert signed_in.cookies("https://dashboard.test/")[0]["value"] == "fixture"

    page.route(
        "https://dashboard.test/",
        lambda route: route.fulfill(content_type="text/html", body="<h1>Signed out</h1>"),
    )
    page.goto("https://dashboard.test/")
    expect(page.get_by_role("heading", name="Signed out")).to_be_visible()
    assert page.context.cookies() == []
