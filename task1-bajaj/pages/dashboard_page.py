from playwright.sync_api import Page

from utils.logger import get_logger


logger = get_logger(__name__)


class DashboardPage:

    def __init__(self, page: Page):

        self.page = page

    def verify_dashboard_url(self, login_url: str):

        current_url = self.page.url

        logger.info(
            "Verifying dashboard URL: %s",
            current_url
        )

        if current_url == login_url:
            raise AssertionError(
                "Login failed: still on login page"
            )

        logger.info(
            "Dashboard navigation verified"
        )

    def get_current_url(self):

        return self.page.url