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

        # Capture screenshot if test failed
        if hasattr(request.node, "rep_call"):

            if request.node.rep_call.failed:

                test_name = (
                    request.node.name
                    .replace("/", "_")
                    .replace(" ", "_")
                )

                try:
                    take_screenshot(
                        page,
                        test_name
                    )

                except Exception as screenshot_error:

                    logger.error(
                        "Failed to capture screenshot: %s",
                        screenshot_error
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
    """
    Store test result on the pytest item so
    fixtures can determine whether the test failed.
    """

    outcome = yield

    report = outcome.get_result()

    setattr(
        item,
        f"rep_{report.when}",
        report
    )