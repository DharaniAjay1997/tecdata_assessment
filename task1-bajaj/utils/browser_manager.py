import os

from playwright.sync_api import (
    Browser,
    BrowserContext,
    Page,
    Playwright,
)

from utils.logger import get_logger


logger = get_logger(__name__)


class BrowserManager:

    def __init__(
        self,
        playwright: Playwright,
        config: dict
    ):
        self.playwright = playwright
        self.config = config

        self.browser: Browser | None = None
        self.context: BrowserContext | None = None
        self.page: Page | None = None

    def start(self) -> Page:

        browser_config = self.config.get(
            "browser",
            {}
        )

        timeout_config = self.config.get(
            "timeouts",
            {}
        )

        headless = os.getenv(
            "HEADLESS",
            str(
                browser_config.get(
                    "headless",
                    True
                )
            )
        ).lower() == "true"

        slow_mo = int(
            os.getenv(
                "SLOW_MO",
                browser_config.get(
                    "slow_mo",
                    0
                )
            )
        )

        default_timeout = int(
            timeout_config.get(
                "default",
                15000
            )
        )

        logger.info(
            "Launching Chromium. headless=%s",
            headless
        )

        self.browser = (
            self.playwright.chromium.launch(
                headless=headless,
                slow_mo=slow_mo
            )
        )

        self.context = (
            self.browser.new_context(
                viewport={
                    "width": 1440,
                    "height": 900
                }
            )
        )

        self.page = self.context.new_page()

        self.page.set_default_timeout(
            default_timeout
        )

        logger.info(
            "Browser started successfully"
        )

        return self.page

    def close(self):

        logger.info(
            "Closing browser"
        )

        if self.context:
            self.context.close()

        if self.browser:
            self.browser.close()

        self.page = None
        self.context = None
        self.browser = None