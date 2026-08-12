# Task 1 - Bajaj eCare Playwright Automation

## Overview

This project implements a Python Playwright automation framework for the
Bajaj eCare Portal login workflow.

Portal:

https://ecare.bajajgeneral.com

The framework follows the Page Object Model (POM) and is designed with
reusability, maintainability, logging, reporting, screenshot capture,
configuration management and Docker execution in mind.

---

## Technology Stack

- Python 3.12
- Playwright
- Pytest
- Pytest HTML
- Docker
- Chromium
- Python Logging
- Git
- YAML configuration
- VNC/Xvfb for interactive browser execution

---

## Framework Architecture

```text
Test Case
   |
   v
Browser Manager
   |
   +---- Config Reader
   |
   v
Bajaj Login Page
   |
   v
CAPTCHA Handler
   |
   v
Dashboard Page
   |
   +---- Screenshot
   |
   +---- Logging
   |
   +---- HTML Report

#Project Structure

task1-bajaj/
|
├── config/
│   └── config.yaml
|
├── pages/
│   ├── bajaj_login_page.py
│   ├── captcha_handler.py
│   └── dashboard_page.py
|
├── utils/
│   ├── browser_manager.py
│   ├── config_reader.py
│   ├── logger.py
│   └── screenshot.py
|
├── tests/
│   └── test_bajaj_login.py
|
├── docker/
│   └── start.sh
|
├── reports/
├── screenshots/
|
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── pytest.ini
├── requirements.txt
└── README.md

# WorkFlow
Launch Browser
      |
      v
Open Bajaj eCare
      |
      v
Verify Login Page
      |
      v
Enter Username
      |
      v
Enter Password
      |
      v
CAPTCHA
      |
      v
Login
      |
      v
Verify Dashboard
      |
      v
Screenshot
      |
      v
HTML Report

Configuration

Credentials are supplied through environment variables.

Create a local .env file:

BAJAJ_USERNAME=your_username
BAJAJ_PASSWORD=your_password

HEADLESS=false
SLOW_MO=100

Never commit real credentials to Git.

.env is included in .gitignore.

Running With Docker

Build the image:

docker compose build

Run the test:

docker compose up

Alternatively:

docker compose run --rm \
  bajaj-playwright \
  pytest tests/test_bajaj_login.py -v
CAPTCHA Handling

CAPTCHA is intentionally not bypassed or automatically solved.

The framework detects the CAPTCHA field and waits for the user to enter
the CAPTCHA manually.

This preserves the security boundary of the authentication system.

For interactive Docker execution, the browser runs using:

Xvfb
   |
   v
Chromium
   |
   v
x11vnc

The VNC display can be used to interact with the browser.

Locator Strategy

The framework prefers stable locators.

Examples:

page.locator("#username")
page.locator("#password")
page.locator("#captchainp")

Where application-specific test IDs or semantic locators are available,
they should be preferred.

The framework avoids unnecessary XPath and CSS chains.

Page Object Model

Page-specific actions are separated from test cases.

Example:

login_page.enter_username(username)
login_page.enter_password(password)
login_page.click_login()

This keeps the test readable and makes locator changes easier to maintain.

Logging

Python logging is used throughout the framework.

Example:

INFO | Opening Bajaj eCare portal
INFO | Login page verification successful
INFO | Entering username
INFO | Entering password
INFO | CAPTCHA detected

Logs help with troubleshooting and test execution analysis.

Screenshots

Screenshots are automatically captured during test teardown,
particularly when a test fails.

Screenshots are stored under:

screenshots/

Example:

test_bajaj_login_20260812_212700.png
HTML Reporting

Pytest HTML reporting is configured.

Reports are generated under:

reports/

Example:

reports/report.html

The report contains:

Test status
Execution details
Failure information
Environment metadata
Error Handling

The framework uses:

Explicit Playwright waits
Assertions
Pytest failure handling
Logging
Automatic screenshots
Configuration validation
CAPTCHA timeout handling

Fixed sleeps are avoided wherever possible.

Credentials Limitation

Valid Bajaj eCare credentials were not provided as part of the assessment
environment.

Therefore, the complete authenticated production workflow could not be
executed against the Bajaj portal.

The framework has nevertheless been implemented for:

Portal navigation
Login page verification
Username handling
Password handling
CAPTCHA detection
Manual CAPTCHA interaction
Login submission
Dashboard verification
Screenshot capture
HTML reporting

Execution of the authenticated portion requires authorized credentials.

Security Considerations

Credentials are not hardcoded in source code.

They are supplied through environment variables:

BAJAJ_USERNAME
BAJAJ_PASSWORD

The .env file must not be committed.

CAPTCHA is not bypassed or programmatically solved.

Future Improvements

For production use, the following could be added:

CI/CD integration
Parallel test execution
Test retry strategy
Centralized test data management
Allure reporting
Secret manager integration
Browser matrix testing
Additional dashboard validations
API-level health checks
Docker-based CI execution
Assessment Status
Implemented
 Python Playwright framework
 Pytest
 Page Object Model
 Configuration management
 Environment-based credentials
 Logging
 Screenshot capture
 HTML reporting
 Docker execution
 CAPTCHA manual handling
 Error handling
Requires Assessment Environment
 Production authentication
 Production CAPTCHA completion
 Authenticated dashboard verification

These require valid authorized Bajaj eCare credentials.


---

## 4. One important change before we move on

Don't leave `dashboard_page.py` pretending that we've verified a dashboard when we haven't.

For now, make it clearly structured for the real selector:

```python
from playwright.sync_api import expect

from utils.logger import get_logger


logger = get_logger(__name__)


class DashboardPage:

    def __init__(self, page):
        self.page = page

    def verify_dashboard(self):
        """
        Verify that the authenticated dashboard is displayed.

        The final dashboard locator should be configured after
        authorized authentication access is available.
        """

        logger.info("Verifying dashboard")

        # TODO:
        # Replace with a stable dashboard-specific locator
        # after authenticated access is available.

        current_url = self.page.url

        logger.info(
            "Current URL after login: %s",
            current_url
        )

        if not current_url:
            raise AssertionError(
                "Dashboard URL could not be determined"
            )

        logger.info(
            "Dashboard verification checkpoint reached"
        )