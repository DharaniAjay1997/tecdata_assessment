from datetime import datetime
from pathlib import Path

from utils.logger import get_logger


logger = get_logger(__name__)


def take_screenshot(page, name: str) -> str:
    """
    Capture a screenshot and return the generated file path.
    """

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

    filename = (
        f"{name}_{timestamp}.png"
    )

    screenshot_path = (
        screenshot_dir / filename
    )

    page.screenshot(
        path=str(screenshot_path),
        full_page=True
    )

    logger.info(
        "Screenshot captured: %s",
        screenshot_path
    )

    return str(screenshot_path)