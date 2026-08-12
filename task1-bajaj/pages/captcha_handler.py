from utils.logger import get_logger


logger = get_logger(__name__)


class CaptchaHandler:

    def __init__(
        self,
        page,
        captcha_input,
        timeout=120000
    ):
        self.page = page
        self.captcha_input = captcha_input
        self.timeout = timeout

    def wait_for_manual_captcha(self):

        logger.info("CAPTCHA detected.")
        logger.info("Please enter the CAPTCHA manually.")

        self.captcha_input.wait_for(
            state="visible",
            timeout=15000
        )

        self.page.wait_for_function(
            """
            () => {
                const element =
                    document.querySelector("#captchainp");

                return element &&
                       element.value.trim().length > 0;
            }
            """,
            timeout=self.timeout
        )

        logger.info(
            "CAPTCHA entered manually."
        )