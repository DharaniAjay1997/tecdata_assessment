from playwright.sync_api import Page, expect

from utils.logger import get_logger


logger = get_logger(__name__)


class EmployeePage:

    def __init__(self, page: Page):

        self.page = page

        self.name = page.get_by_test_id(
            "employee-name"
        )

        self.email = page.get_by_test_id(
            "employee-email"
        )

        self.phone = page.get_by_test_id(
            "employee-phone"
        )

        self.department = page.get_by_test_id(
            "employee-department"
        )

        self.submit_button = page.get_by_test_id(
            "employee-submit"
        )

        self.table = page.get_by_test_id(
            "employee-table"
        )

        self.empty_state = page.get_by_test_id(
            "employee-empty"
        )

    def create_employee(
        self,
        employee
    ):

        logger.info(
            "Creating employee: %s",
            employee["name"]
        )

        self.name.fill(
            employee["name"]
        )

        self.email.fill(
            employee["email"]
        )

        self.phone.fill(
            employee["phone"]
        )

        self.department.select_option(
            employee["department"]
        )

        self.submit_button.click()

        expect(
            self.table
        ).to_be_visible()

        logger.info(
            "Employee created successfully"
        )

    def verify_employee(
        self,
        employee
    ):

        logger.info(
            "Verifying employee: %s",
            employee["name"]
        )

        row = self.table.locator(
            "tbody tr"
        ).filter(
            has_text=employee["name"]
        )

        expect(
            row
        ).to_be_visible()

        expect(
            row
        ).to_contain_text(
            employee["email"]
        )

        expect(
            row
        ).to_contain_text(
            employee["phone"]
        )

        expect(
            row
        ).to_contain_text(
            employee["department"]
        )

        logger.info(
            "Employee verification successful"
        )