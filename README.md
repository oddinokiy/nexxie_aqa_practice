# Playwright E2E Test Automation

[![Portfolio checks](https://github.com/oddinokiy/nexxie_aqa_practice/actions/workflows/playwright.yml/badge.svg)](https://github.com/oddinokiy/nexxie_aqa_practice/actions/workflows/playwright.yml)

Portfolio project with **12 end-to-end UI test scenarios** for a web-based social and chat platform. The suite covers critical user journeys, negative checks, authenticated flows, and sandbox payment scenarios.

## What is covered

| Area | Example scenarios |
| --- | --- |
| Authentication | Sign in, saved session, rejected login after account deletion |
| Registration | New user registration, email verification, reuse of a deleted email |
| Account lifecycle | Profile update, photo upload, account deletion |
| Messaging | Open chat, send a message, prevent an empty message |
| Sandbox payments | Purchase coins and an incognito subscription |

Detailed scenarios and expected results are documented in [docs/TEST_CASES.md](docs/TEST_CASES.md).

## Tech stack

- Python 3.11+
- Playwright
- Pytest and pytest-playwright
- Allure results with screenshots on failure
- GitHub Actions
- Page objects for reusable registration, profile, and chat actions

## Project structure

```text
.
├── .github/workflows/     # CI checks
├── auth/                  # Local storage state (JSON is not committed)
├── docs/                  # Test case documentation
├── pages/                 # Reusable page objects
├── tests/                 # E2E scenarios and test assets
├── conftest.py            # Browser context and Allure screenshot hook
├── pytest.ini             # Pytest configuration and markers
└── requirements.txt
```

## Run the same checks as CI

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
pytest -o addopts= --collect-only -q
python -m playwright install chromium
pytest tests/test_data_factory_unit.py tests/test_browser_smoke.py \
  --tracing=retain-on-failure --alluredir=allure-results
```

Collection lists 12 sandbox scenarios, two browser smoke checks, and two unit tests. The smoke checks launch Chromium against intercepted fixture pages and exercise navigation and clean browser contexts. They run without live sandbox access or credentials. GitHub Actions uploads Allure results and retains Playwright traces from failed smoke tests.

## Run a browser scenario

Use an authorized sandbox test account. Install Chromium and save a session locally before running the profile navigation scenario:

```bash
python -m playwright install chromium
playwright codegen --save-storage=auth/user.json https://dashboard4.nx-sandbox.com
pytest --live-sandbox tests/test_authenticated_session.py --alluredir=allure-results
```

Sign in in the browser opened by codegen and close it to save the session. Refresh the session if it expires. Keep `auth/user.json` local because it contains session data. The sign-in and messaging scenario separately reads `NX_TEST_USERNAME` and `NX_TEST_PASSWORD` from the environment.

External scenarios require the explicit `--live-sandbox` flag. Pytest excludes three `manual_verification` scenarios and two `payment` scenarios by default. The other browser scenarios include registration, account deletion, profile updates, and message sending. Run individual files with dedicated sandbox data. Failure screenshots are attached to Allure for browser test failures during execution.

## Author

[Nikita Sharoiko-Shakhrai](https://www.linkedin.com/in/nikita-sharoiko-shakhrai-543aba267/) — QA Engineer focused on Python test automation.
