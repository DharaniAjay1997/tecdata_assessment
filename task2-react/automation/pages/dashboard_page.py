from playwright.sync_api import Page, expect

from utils.logger import get_logger


logger = get_logger(__name__)


class DashboardPage:

    def __init__(self, page: Page):

        self.page = page

        self.dashboard_title = page.get_by_role(
            "heading",
            name="Employee Dashboard"
        )

        self.logout_button = page.get_by_test_id(
            "logout-button"
        )

    def verify_loaded(self):

        logger.info(
            "Verifying Employee Dashboard"
        )

        expect(
            self.dashboard_title
        ).to_be_visible()

        expect(
            self.logout_button
        ).to_be_visible()

        logger.info(
            "Dashboard verification successful"
        )

    def logout(self):

        logger.info(
            "Logging out"
        )

        self.logout_button.click()

        logger.info(
            "Logout completed"
        )