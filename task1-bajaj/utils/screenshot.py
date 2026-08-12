from datetime import datetime
from pathlib import Path

from utils.logger import get_logger


logger = get_logger(__name__)


def take_screenshot(page, name):

    screenshot_dir = (
        Path(__file__).resolve().parent.parent
        / "screenshots"
    )

    screenshot_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    path = (
        screenshot_dir
        / f"{name}_{timestamp}.png"
    )

    page.screenshot(
        path=str(path),
        full_page=True
    )

    logger.info(
        "Screenshot saved: %s",
        path
    )

    return str(path)