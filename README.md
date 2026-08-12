This repository contains the implementation for both tasks in the assessment.

Task 1 – Bajaj eCare Login Automation

Automated the Bajaj eCare Portal login flow using Python Playwright and Pytest.

Flow
Open Portal
   ↓
Enter Username
   ↓
Enter Password
   ↓
CAPTCHA
   ↓
Login
   ↓
Dashboard Verification
Technologies
Python
Playwright
Pytest
Docker
Logging
HTML Reporting
Screenshots
Page Object Model (POM)

Note: Bajaj eCare credentials were not provided, so the login flow was implemented and validated up to the CAPTCHA stage.

Task 2 – React Portal & Playwright Automation

Created a React-based employee portal and automated the complete employee creation workflow.

Flow
Open Portal
   ↓
Login
   ↓
CAPTCHA
   ↓
Dashboard
   ↓
Employee Form
   ↓
Generate Random Employee Data
   ↓
Submit
   ↓
Verify Employee Record
Technologies
React.js
Vite
CSS
Python
Playwright
Pytest
Docker
HTML Reporting
Logging
Page Object Model (POM)
Project Structure
bajaj-playwright-assessment/
│
├── task1-bajaj/
│   ├── config/
│   ├── pages/
│   ├── utils/
│   ├── tests/
│   ├── reports/
│   ├── screenshots/
│   └── Dockerfile
│
├── task2-react/
│   ├── frontend/
│   └── automation/
│
├── README.md
└── .gitignore
Running with Docker

Build the required images:

docker compose build

Run the services/tests:

docker compose up

Test reports and screenshots are generated under the respective reports/ and screenshots/ directories.

Key Automation Practices
Page Object Model
Stable data-testid locators
Explicit waits
Configuration management
Logging
Exception handling
Screenshot capture
HTML test reporting
Dockerized execution
