import logging
from pathlib import Path


def get_logger(name="automation"):
    """Create and return a configured application logger."""

    log_directory = Path(__file__).resolve().parent.parent / "reports"
    log_directory.mkdir(parents=True, exist_ok=True)

    log_file = log_directory / "execution.log"

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger