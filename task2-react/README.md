# Task 2 - React Portal & Playwright Automation

## Overview

This project implements a React-based employee management portal and a
Python Playwright automation framework to validate the complete user flow.

The application contains:

- Login
- Password authentication
- Image CAPTCHA
- Dashboard
- Employee CRUD functionality

The automation framework validates the end-to-end workflow using Playwright,
Pytest and the Page Object Model (POM).

---

## Objective

Develop a React application and automate the following workflow:

Open React Portal
        |
        v
Login
        |
        v
Enter Username
        |
        v
Enter Password
        |
        v
Complete CAPTCHA
        |
        v
Dashboard
        |
        v
Generate Random Employee Data
        |
        v
Fill Employee Form
        |
        v
Submit
        |
        v
Verify Employee Record
        |
        v
Generate Screenshot
        |
        v
Generate HTML Report

---

## Technology Stack

### Frontend

- React.js
- Vite
- JavaScript
- CSS
- Bootstrap / CSS components

### Automation

- Python
- Playwright
- Pytest
- Pytest HTML

### DevOps / Execution

- Docker
- Docker Compose
- Git

### Framework Features

- Page Object Model
- Stable locator strategy
- Explicit waits
- Configuration management
- Logging
- Screenshot capture
- HTML reporting
- Exception handling
- Reusable components
- Random test data generation

---

## Project Structure

```text
task2-react/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── ...
│   │
│   ├── package.json
│   ├── vite.config.js
│   ├── Dockerfile
│   └── ...
│
├── automation/
│   ├── config/
│   │   └── config.yaml
│   │
│   ├── pages/
│   │   ├── login_page.py
│   │   ├── dashboard_page.py
│   │   └── employee_page.py
│   │
│   ├── utils/
│   │   ├── browser_manager.py
│   │   ├── config_reader.py
│   │   ├── logger.py
│   │   └── screenshot.py
│   │
│   ├── tests/
│   │   └── test_employee_flow.py
│   │
│   ├── reports/
│   ├── screenshots/
│   │
│   ├── conftest.py
│   ├── pytest.ini
│   ├── requirements.txt
│   ├── Dockerfile
│   └── docker-compose.yml
│
└── README.md

React Application
Login Page

The login page contains:

Username
Password
Image CAPTCHA
CAPTCHA input
CAPTCHA refresh
Login button
Login validation/error message

Stable data-testid attributes are used for automation.

Example:

username
password
captcha-image
captcha-input
captcha-refresh
login-button
login-error
Using stable test IDs allows the automation framework to avoid fragile
selectors.

#Dashboard

After successful authentication, the user is redirected to the dashboard.

The dashboard provides access to employee management functionality.

Example workflow:

Login
  |
  v
Dashboard
  |
  v
Employee Management

#Employee Management

The employee module provides an employee creation form.

Example fields:

Employee Name
Email
Phone
Department
Designation
Salary

After submission, the newly created employee is displayed in the employee
records/table.

The automation verifies that the submitted employee appears successfully.

Automation Framework
Page Object Model

The framework follows the Page Object Model.

LoginPage

Responsible for:

Opening the application
Entering username
Entering password
Handling CAPTCHA
Clicking login
Validating login errors

Example:

login_page.enter_username(username)
login_page.enter_password(password)
login_page.enter_captcha(captcha)
login_page.click_login()
DashboardPage

Responsible for:

Dashboard verification
Navigation to employee management

Example:
dashboard_page.verify_dashboard()

EmployeePage

Responsible for:

Filling employee form
Submitting employee
Verifying employee record

Example:

employee_page.fill_employee(employee)
employee_page.submit()
employee_page.verify_employee(employee)
Locator Strategy

The framework prioritizes stable selectors.

Example:

page.get_by_test_id("username")
page.get_by_test_id("password")
page.get_by_test_id("captcha-input")
page.get_by_test_id("login-button")

This is preferred over deeply nested CSS selectors or XPath.

Explicit Waits

The framework relies on Playwright's built-in waiting mechanisms and
explicit assertions.

Example:

expect(
    page.get_by_test_id("login-button")
).to_be_visible()

Unnecessary fixed sleeps such as:

time.sleep(5)

are avoided.

Random Employee Data

Employee data is generated dynamically during the test.

Example:

Name: Randomly generated
Email: Randomly generated
Phone: Randomly generated
Department: Randomly selected
Designation: Randomly selected
Salary: Randomly generated

This demonstrates reusable test-data generation rather than hardcoded
test values.

Test Scenario

The primary automated test validates the complete employee creation flow.

1. Open React Portal
2. Verify Login Page
3. Enter Username
4. Enter Password
5. Complete CAPTCHA
6. Click Login
7. Verify Dashboard
8. Navigate to Employee Management
9. Generate random employee data
10. Fill employee form
11. Submit employee
12. Verify employee record
13. Capture screenshot
14. Generate HTML report
Configuration Management

Application configuration is kept outside the test logic.

Example:

portal:
  url: http://frontend:5173

credentials:
  username: testuser
  password: testpassword

This allows the same automation framework to run against different
environments without changing the test implementation.

Logging

Python logging is used throughout the automation framework.

Example:

INFO | Opening React portal
INFO | Login page verified
INFO | Entering username
INFO | Entering password
INFO | CAPTCHA completed
INFO | Login successful
INFO | Dashboard verified
INFO | Generating employee data
INFO | Employee submitted
INFO | Employee record verified

Logs make failures easier to diagnose.

Screenshot Capture

Screenshots are captured during test execution, especially when a test
fails.

Screenshots are stored under:

automation/screenshots/

Example:

test_employee_creation_20260812_181144.png
HTML Reporting

Pytest HTML reporting is enabled.

Reports are generated under:

automation/reports/

Example:

reports/report.html

The report provides:

Test name
Test result
Execution time
Environment information
Failure details
Test metadata
Exception Handling

The framework handles failures using:

Playwright assertions
Pytest exceptions
Explicit waits
Logging
Screenshot capture
Configuration validation

A failure should provide enough information to identify the failing
component without manually reproducing the entire test.

Docker

The automation framework is executed inside Docker.

The React frontend and Playwright automation run as separate services.

                  Docker Compose
                       |
             +---------+---------+
             |                   |
             v                   v
       React Frontend       Playwright
       localhost:5173       Automation
             |                   |
             +---------+---------+
                       |
                    Browser

This ensures a consistent execution environment.

Running the Application

From the task2-react directory:

docker compose build

Start the application:

docker compose up

The React application should be available at:

http://localhost:5173
Running Automation

Run the Playwright test through Docker:

docker compose run --rm \
  playwright \
  pytest tests/test_employee_flow.py -v

Or, if the service is already running:

docker compose exec playwright \
  pytest tests/test_employee_flow.py -v
Expected Result

Successful execution should produce:

============================= test session starts =============================

tests/test_employee_flow.py::test_employee_creation PASSED

============================== 1 passed ========================================

And generate:

reports/report.html

and screenshots under:

screenshots/
Testability

The React application was designed with automation in mind.

Stable data-testid attributes are provided for important elements.

Example:

<input data-testid="username" />

<input data-testid="password" />

img data-testid="captcha-image"

<input data-testid="captcha-input" />

button data-testid="captcha-refresh"

<button data-testid="login-button">

This makes the application easier to automate and reduces test
maintenance.

CAPTCHA

The assessment includes an image CAPTCHA.

The CAPTCHA is intentionally implemented as a testable application
component rather than attempting to bypass or solve a third-party
production CAPTCHA.

For automation purposes, the test environment provides a deterministic
CAPTCHA workflow so that the complete automation flow can be demonstrated.

Design Decisions
Page Object Model

Separates page interaction from test logic.

Benefits:

Reusable page methods
Easier maintenance
Cleaner test cases
Centralized locators
Test IDs

Stable data-testid attributes are used for automation-critical elements.

Benefits:

Stable locators
Less dependency on UI styling
Reduced XPath/CSS fragility
Docker

Docker provides a consistent execution environment for:

Python
Playwright
Chromium
Node.js
React
Configuration

Environment-specific settings are separated from the automation code.

Logging

Provides visibility into test execution and failures.

Reporting

HTML reports provide an easily reviewable test execution summary.

Expected Assessment Outcome

This task demonstrates:

React.js development
Python Playwright automation
Pytest
Page Object Model
Locator strategy
Explicit waits
Configuration management
Logging
Reporting
Exception handling
Reusable automation components
Docker-based execution
End-to-end UI testing
Future Improvements

For production-level implementation, the following could be added:

Backend API with persistent employee storage
PostgreSQL database
Employee update/delete automation
API + UI test integration
CI/CD pipeline
Parallel Playwright execution
Allure reporting
Browser matrix testing
Test data factories
Authentication state management
Accessibility testing
API mocking
Environment-specific configuration

### Recommended final Task 2 README location

```text
task2-react/README.md
