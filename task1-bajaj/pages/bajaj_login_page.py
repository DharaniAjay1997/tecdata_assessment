from playwright.sync_api import Page, expect

from utils.logger import get_logger


logger = get_logger(__name__)


class BajajLoginPage:

    def __init__(self, page: Page, base_url: str):

        self.page = page
        self.base_url = base_url

        # Login fields
        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.remember_me = page.locator("#rememberMe")

        # CAPTCHA
        self.captcha_input = page.locator("#captchainp")

        # Login button
        self.login_button = page.locator(
            'input[type="submit"]'
        )

    def open(self):

        logger.info(
            "Opening Bajaj eCare portal: %s",
            self.base_url
        )

        self.page.goto(
            self.base_url,
            wait_until="domcontentloaded",
            timeout=30000
        )

        logger.info(
            "Bajaj eCare portal opened"
        )

    def verify_login_page(self):

        logger.info(
            "Verifying login page"
        )

        expect(
            self.username
        ).to_be_visible()

        expect(
            self.password
        ).to_be_visible()

        expect(
            self.captcha_input
        ).to_be_visible()

        logger.info(
            "Login page verification successful"
        )

    def enter_username(self, username: str):

        logger.info(
            "Entering username"
        )

        self.username.fill(username)

    def enter_password(self, password: str):

        logger.info(
            "Entering password"
        )

        self.password.fill(password)

    def enter_captcha(self, captcha: str):

        logger.info(
            "Entering CAPTCHA"
        )

        self.captcha_input.fill(captcha)

    def click_login(self):

        logger.info(
            "Clicking login button"
        )

        expect(
            self.login_button
        ).to_be_enabled()

        self.login_button.click()