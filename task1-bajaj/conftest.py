import pytest

from playwright.sync_api import sync_playwright

from utils.browser_manager import BrowserManager
from utils.config_reader import ConfigReader
from utils.logger import get_logger
from utils.screenshot import take_screenshot


logger = get_logger(__name__)


@pytest.fixture(scope="session")
def config():

    return ConfigReader()


@pytest.fixture
def page(config, request):

    logger.info(
        "Starting test: %s",
        request.node.nodeid
    )

    with sync_playwright() as playwright:

        browser_manager = BrowserManager(
            playwright,
            config.config
        )

        page = browser_manager.start()

        yield page

        # Capture screenshot automatically
        # when the test fails.

        if hasattr(request.node, "rep_call"):

            if request.node.rep_call.failed:

                try:

                    take_screenshot(
                        page,
                        request.node.name
                    )

                except Exception as exc:

                    logger.exception(
                        "Failed to capture failure screenshot: %s",
                        exc
                    )

        browser_manager.close()

    logger.info(
        "Completed test: %s",
        request.node.nodeid
    )


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(
    item,
    call
):

    outcome = yield

    report = outcome.get_result()

    setattr(
        item,
        f"rep_{report.when}",
        report
    )