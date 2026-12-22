# SauceDemo UI Test Automation

[![Playwright UI Tests](https://github.com/warabhorn16/saucedemo-test-automation/actions/workflows/tests.yml/badge.svg)](https://github.com/warabhorn16/saucedemo-test-automation/actions/workflows/tests.yml)

A UI Test Automation Portfolio project built with **Python, Playwright, and Pytest** to validate the core shopping workflows of the [SauceDemo](https://www.saucedemo.com/) web application.

This project demonstrates practical QA Automation skills, including test case design, Page Object Model (POM), reusable test components, test data management, regression testing, failure screenshot capture, HTML test reporting, and Continuous Integration (CI) with GitHub Actions.

The project also explores **AI-assisted browser testing** using Playwright MCP and GitHub Copilot Agent to inspect web elements, interact with the browser, and evaluate application behavior based on observed evidence.

---

## Project Overview

| Item | Details |
|---|---|
| Project Type | Web UI Test Automation |
| Application Under Test | [SauceDemo](https://www.saucedemo.com/) |
| Programming Language | Python |
| Automation Framework | Playwright |
| Test Framework | Pytest |
| Design Pattern | Page Object Model (POM) |
| Test Data Management | Separate test data modules |
| Test Reporting | pytest-html |
| CI/CD | GitHub Actions |
| Browser | Chromium |
| Total Automated Test Cases | 51 |
| AI-Assisted Testing | Playwright MCP and GitHub Copilot Agent |

## Project Objectives

- Automate critical end-to-end shopping workflows.
- Validate application behavior through positive and negative test scenarios.
- Apply the Page Object Model to improve code organization and maintainability.
- Use reusable Pytest fixtures to reduce repetitive test setup.
- Separate test data from test logic.
- Capture screenshots when test execution fails.
- Generate HTML reports for test result review.
- Execute automated regression tests through GitHub Actions.
- Explore AI-assisted browser testing using Playwright MCP.

## Test Coverage

The project contains **51 automated test cases** across five test modules.

| Test Module | Test Cases | Coverage |
|---|---:|---|
| Login | 9 | Authentication, valid and invalid credentials, and login validation |
| Products | 18 | Product listing, product information, sorting, and product interactions |
| Cart | 5 | Adding and removing products, cart contents, and cart navigation |
| Checkout | 14 | Checkout information, form validation, order review, and order completion |
| Menu | 5 | Navigation menu, application links, logout, and application state reset |
| **Total** | **51** | |

The test suite covers successful workflows and relevant error-handling scenarios to validate expected application behavior.

## Test Execution Results

The latest local test execution completed successfully:

```text
51 passed
```

All 51 automated test cases passed in the local test environment.

Test results can also be reviewed through the generated HTML report and GitHub Actions workflow runs.

## Test Case Portfolio

Test cases are documented in an Excel workbook to support test planning, execution, and review.

The workbook includes:

- Test Case ID and test module
- Test scenario and preconditions
- Test steps and test data
- Expected results
- Actual results and execution status
- Priority and automation status
- Evidence and notes

**[View Test Case Portfolio (Excel)](docs/SauceDemo_Test_Cases.xlsx)**

## Tech Stack

- **Python** — Programming language for test automation.
- **Playwright** — Browser automation and UI interaction.
- **Pytest** — Test execution, assertions, fixtures, and test organization.
- **pytest-html** — HTML test report generation.
- **Page Object Model (POM)** — Separates page locators and actions from test logic.
- **Git and GitHub** — Version control and source code management.
- **GitHub Actions** — Automated test execution on pushes and pull requests.
- **Playwright MCP** — Browser interaction tools for AI-assisted testing.
- **GitHub Copilot Agent** — AI agent used with Playwright MCP for browser exploration and interactive testing.

## Project Structure

```text
saucedemo-test-automation/
├── .github/
│   └── workflows/
│       └── tests.yml
├── .playwright-mcp/
│   └── MCP-generated browser files
├── pages/
│   ├── base_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── login_page.py
│   ├── menu_page.py
│   ├── order_complete_page.py
│   ├── order_review_page.py
│   ├── product_detail_page.py
│   └── products_page.py
├── test_data/
│   ├── checkout_data.py
│   ├── login_data.py
│   └── products_data.py
├── tests/
│   ├── test_cart.py
│   ├── test_checkout.py
│   ├── test_login.py
│   ├── test_menu.py
│   └── test_products.py
├── docs/
│   └── SauceDemo_Test_Cases.xlsx
├── .gitignore
├── config.py
├── conftest.py
├── pytest.ini
├── README.md
└── requirements.txt
```

### Key Components

- **pages/** — Contains Page Object classes, locators, and reusable page actions.
- **test_data/** — Stores test data separately from test logic.
- **tests/** — Contains automated test cases organized by application feature.
- **config.py** — Stores application URLs and configuration values.
- **conftest.py** — Manages shared Pytest fixtures and test hooks.
- **pytest.ini** — Stores Pytest configuration and test markers.
- **.github/workflows/** — Contains GitHub Actions workflow configuration.
- **docs/** — Contains the Excel test case portfolio.

The `.playwright-mcp/` directory contains files generated during MCP-assisted browser exploration. Temporary files, sensitive information, and unnecessary session artifacts should be excluded from version control.

## Test Automation Design

### 1. Page Object Model (POM)

The project applies the Page Object Model to separate page-specific locators and interactions from test logic.

Each page class encapsulates the elements and actions associated with a particular page or workflow.

**Benefits:**

- Reduces duplicated locator and interaction code.
- Makes test cases easier to read and maintain.
- Centralizes page-level interactions.
- Encourages reusable automation components.

### 2. Pytest Fixtures

Shared test setup is managed through Pytest fixtures in `conftest.py`.

Examples include:

- `login_page` — Opens the application and provides a `LoginPage` object.
- `products_page` — Logs in with valid test credentials and provides a `ProductsPage` object.

Fixtures reduce repetitive setup code and keep test cases focused on the behavior being tested.

### 3. Test Data Management

Test data is organized into separate modules under `test_data/`.

This approach separates test inputs from test logic, making test data easier to reuse, maintain, and update.

### 4. Failure Screenshot Capture

A custom Pytest reporting hook in `conftest.py` captures a full-page screenshot when a test fails during its call phase.

Screenshots are saved under:

```text
test-results/screenshots/
```

These screenshots provide visual evidence to support debugging and failure investigation.

### 5. HTML Test Reporting

The project uses `pytest-html` to generate self-contained HTML reports containing test execution results.

The report can be generated locally and opened in a browser for review.

## AI-Assisted Testing with Playwright MCP

This project explores **Playwright MCP and GitHub Copilot Agent** alongside the existing Python and Pytest automation framework.

Playwright MCP provides browser interaction tools that an AI agent can use to inspect and interact with a web application.

The AI-assisted browser testing workflow includes:

- **Browser Navigation:** Opening the application and navigating to target pages.
- **Page Inspection:** Reviewing page snapshots and identifying interactive elements.
- **Browser Interaction:** Filling form fields and clicking buttons.
- **State Verification:** Observing page states, URLs, and application responses after interactions.
- **Expected Result Validation:** Comparing observed behavior against expected test outcomes.
- **Evidence-Based Reporting:** Reviewing tool calls, tool results, and page snapshots to support test conclusions.

This exploration provides practical experience in using AI agents for browser-based testing, writing clear test instructions, defining expected results, and evaluating evidence rather than relying solely on AI-generated summaries.

### Relationship to the Existing Automation Framework

The project uses two complementary approaches:

**Python + Playwright + Pytest**

A structured, executable UI automation suite designed for repeatable testing and regression testing.

**Playwright MCP + GitHub Copilot Agent**

An AI-assisted approach for browser exploration, interactive test execution, and observation of application behavior.

MCP-assisted test runs are separate from the 51 Pytest automated test cases. They are not counted as additional Pytest tests unless the scenarios are separately implemented in the executable test suite.

## Continuous Integration with GitHub Actions

GitHub Actions is configured to run the automated test suite when code is pushed to the `main` branch or when a pull request targets `main`.

The workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Installs Chromium and its required system dependencies.
5. Runs the Pytest test suite.
6. Uploads failure screenshot artifacts when the workflow fails, according to the workflow configuration.

**Workflow configuration:** `.github/workflows/tests.yml`

[View GitHub Actions Workflow Runs](https://github.com/warabhorn16/saucedemo-test-automation/actions)

## Getting Started

### Prerequisites

- Python 3.13 or a compatible Python version.
- Git.
- Internet access to install dependencies and access SauceDemo.

### 1. Clone the Repository

```bash
git clone https://github.com/warabhorn16/saucedemo-test-automation.git
cd saucedemo-test-automation
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

## Running Tests

### 1. Run All Tests

```bash
pytest -v
```

### 2. Run a Specific Test Module

Run login tests:

```bash
pytest tests/test_login.py -v
```

Run checkout tests:

```bash
pytest tests/test_checkout.py -v
```

### 3. Run Tests by Marker

Run login tests using the Pytest marker:

```bash
pytest -m login -v
```

### 4. Run Tests with a Visible Browser

```bash
pytest -v --headed
```

### 5. Generate an HTML Test Report

Create the reports directory if it does not exist:

```bash
mkdir -p reports
```

Generate a self-contained HTML report:

```bash
pytest -v --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in a browser to review the test results.

## Test Results and Artifacts

Test execution results can be reviewed through:

- Local Pytest terminal output.
- Generated HTML test reports.
- GitHub Actions workflow runs.

Failure screenshots are saved locally under:

```text
test-results/screenshots/
```

The GitHub Actions workflow is configured to upload failure screenshot artifacts according to its workflow settings.

Test reports and screenshots are not committed to the repository by default.

## Skills Demonstrated

- Python programming for test automation.
- Web UI automation using Playwright.
- Test case design and regression testing.
- Positive and negative test scenarios.
- Page Object Model implementation.
- Pytest fixtures and test organization.
- Test data separation and reuse.
- HTML test reporting and failure investigation.
- Browser inspection and evidence-based evaluation.
- AI-assisted testing with Playwright MCP.
- Git and GitHub version control.
- CI automation using GitHub Actions.

## Author

**QA Automation Portfolio Project**

[GitHub Repository](https://github.com/warabhorn16/saucedemo-test-automation)