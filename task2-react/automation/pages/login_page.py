from playwright.sync_api import Page, expect

from utils.logger import get_logger


logger = get_logger(__name__)


class LoginPage:

    def __init__(
        self,
        page: Page,
        base_url: str
    ):
        self.page = page
        self.base_url = base_url

        self.username = page.get_by_test_id(
            "username"
        )

        self.password = page.get_by_test_id(
            "password"
        )

        self.captcha_image = page.get_by_test_id(
            "captcha-image"
        )

        self.captcha_input = page.get_by_test_id(
            "captcha-input"
        )

        self.captcha_refresh = page.get_by_test_id(
            "captcha-refresh"
        )

        self.login_button = page.get_by_test_id(
            "login-button"
        )

        self.login_error = page.get_by_test_id(
            "login-error"
        )

    def open(self):

        logger.info(
            "Opening portal: %s",
            self.base_url
        )

        self.page.goto(
            self.base_url,
            wait_until="domcontentloaded"
        )

        expect(
            self.username
        ).to_be_visible()

        logger.info(
            "Login page loaded successfully"
        )

    def get_captcha(self):

        expect(
            self.captcha_image
        ).to_be_visible()

        captcha = (
            self.captcha_image.inner_text()
        )

        if not captcha:
            raise ValueError(
                "CAPTCHA value is empty"
            )

        return captcha.strip()

    def login(
        self,
        username: str,
        password: str
    ):

        try:

            logger.info(
                "Entering username"
            )

            self.username.fill(username)

            logger.info(
                "Entering password"
            )

            self.password.fill(password)

            captcha = self.get_captcha()

            logger.info(
                "CAPTCHA retrieved successfully"
            )

            self.captcha_input.fill(
                captcha
            )

            self.login_button.click()

            logger.info(
                "Login submitted"
            )

        except Exception:

            logger.exception(
                "Login operation failed"
            )

            raise

    def verify_login_error(
        self,
        message: str
    ):

        expect(
            self.login_error
        ).to_contain_text(message)