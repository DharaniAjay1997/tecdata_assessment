import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.employee_page import EmployeePage
from utils.random_data import generate_employee
from utils.logger import get_logger
from utils.screenshot import take_screenshot

logger = get_logger(__name__)


@pytest.mark.smoke
@pytest.mark.employee
def test_employee_creation(
    page,
    config
):

    portal_config = config.get_section(
        "portal"
    )

    credentials = config.get_section(
        "credentials"
    )

    login_page = LoginPage(
        page,
        portal_config["url"]
    )

    dashboard_page = DashboardPage(
        page
    )

    employee_page = EmployeePage(
        page
    )

    # Open portal
    login_page.open()

    # Login
    login_page.login(
        username=credentials["username"],
        password=credentials["password"],
    )

    # Verify dashboard
    dashboard_page.verify_loaded()

    take_screenshot(
    page,
    "dashboard"
)

    # Generate random employee
    employee = generate_employee()
    

    logger.info(
        "Generated employee data: %s",
        employee
    )

    # Create employee
    employee_page.create_employee(
        employee
    )

    # Verify employee
    employee_page.verify_employee(
        employee
    )

    take_screenshot(
    page,
    "employee_created"
)