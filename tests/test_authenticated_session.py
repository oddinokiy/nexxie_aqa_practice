from playwright.sync_api import Page

from pages.profile_page import assert_profile_settings_navigation


def test_authenticated_user_can_open_profile_settings(page: Page):
    assert_profile_settings_navigation(page, "https://dashboard4.nx-sandbox.com")
