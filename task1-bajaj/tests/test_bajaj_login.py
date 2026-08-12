import pytest

from pages.bajaj_login_page import BajajLoginPage
from pages.captcha_handler import CaptchaHandler
from pages.dashboard_page import DashboardPage
from utils.logger import get_logger
from utils.screenshot import take_screenshot


logger = get_logger(__name__)


@pytest.mark.smoke
@pytest.mark.login
def test_bajaj_login(page, config):

    portal_config = config.get_section("portal")
    credentials = config.get_section("credentials")
    captcha_config = config.get_section("captcha")

    username = credentials.get("username")
    password = credentials.get("password")

    if not username or not password:
        pytest.skip(
        "Bajaj eCare credentials were not provided. "
        "Set BAJAJ_USERNAME and BAJAJ_PASSWORD to execute "
        "the authenticated login flow."
    )


    login_page = BajajLoginPage(
        page,
        portal_config["url"]
    )

    captcha_handler = CaptchaHandler(
        page,
        login_page.captcha_input,
        captcha_config["timeout"]
    )

    dashboard_page = DashboardPage(page)

    # 1. Open portal
    login_page.open()

    # 2. Verify login page
    login_page.verify_login_page()

    # 3. Credentials
    login_page.enter_username(username)
    login_page.enter_password(password)

    # 4. CAPTCHA
    captcha_handler.wait_for_manual_captcha()

    # 5. Login
    login_page.click_login()

    # 6. Dashboard verification
    page.wait_for_load_state(
        "domcontentloaded",
        timeout=30000
    )

    dashboard_page.verify_dashboard_url(
        portal_config["url"]
    )

    # 7. Screenshot
    take_screenshot(
        page,
        "bajaj_dashboard"
    )

    logger.info(
        "Bajaj eCare login flow completed successfully"
    )