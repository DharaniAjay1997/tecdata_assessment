import pytest


if __name__ == "__main__":

    exit_code = pytest.main(
        [
            "-v",
            "--html=reports/report.html",
            "--self-contained-html",
        ]
    )

    raise SystemExit(exit_code)