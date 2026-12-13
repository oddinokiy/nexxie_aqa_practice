from playwright.sync_api import Page, expect


def assert_profile_settings_navigation(page: Page, dashboard_url: str):
    page.goto(f"{dashboard_url}/#/session/search")
    expect(page).to_have_url(f"{dashboard_url}/#/session/search")
    page.locator(".profile-area").click()
    expect(page).to_have_url(f"{dashboard_url}/#/session/my/edit-profile")
