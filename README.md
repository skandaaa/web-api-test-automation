# Web and API Test Automation Framework

A QA portfolio project demonstrating manual testing, browser automation, API testing, test reporting, and defect documentation using a public demo e-commerce application and a public practice REST API.

## Project Overview

This project covers end-to-end testing of the SauceDemo demo e-commerce website and API testing of JSONPlaceholder. It includes manual test cases, Selenium automation with Pytest, Playwright automation with Pytest, and Postman API tests.

### Applications Under Test

- **Web application:** https://www.saucedemo.com/
- **Practice REST API:** https://jsonplaceholder.typicode.com/

> Note: JSONPlaceholder is a simulated REST API. POST, PUT, and DELETE operations return simulated responses and do not permanently persist changes.

## Technology Stack

- Python 3.15.2
- Selenium
- Playwright
- Pytest
- pytest-html
- Postman
- Git and GitHub

## Project Structure

```text
web-api-test-automation/
├── manual-testing/
│   ├── SauceDemo_Manual_Test_Cases.xlsx
│   └── bug-reports.md
├── selenium-automation/
│   ├── pages/
│   ├── tests/
│   ├── conftest.py
│   └── pytest.ini
├── playwright-automation/
│   └── tests/
├── api-testing/
│   ├── postman-collection.json
│   └── api-test-cases.md
├── reports/
│   └── playwright-report.html
├── requirements.txt
├── .gitignore
└── README.md
```

## Testing Coverage

### 1. Manual Testing – SauceDemo

- Tested login, product listing, cart, and checkout flows.
- Prepared and executed 23 manual test cases.
- Recorded the execution result for each test case.

**Execution result:** 23/23 test cases passed.

### 2. Selenium Automation – SauceDemo

- Implemented browser automation using Selenium and Pytest.
- Used the Page Object Model (POM) to separate page locators/actions from test cases.
- Covered login, products, cart, and checkout scenarios.

Run from the project root after activating the virtual environment:

```cmd
pytest selenium-automation/tests/ -v
```

**Execution result:** 17/17 tests passed.

### 3. Playwright Automation – SauceDemo

- Automated login, product listing and sorting, cart, and checkout scenarios.
- Used the Pytest Playwright `page` fixture.
- Generated an HTML execution report.

Run from the project root:

```cmd
pytest playwright-automation/tests/ -v --browser chromium --html=reports/playwright-report.html --self-contained-html
```

**Execution result:** 12/12 tests passed.

HTML report: `reports/playwright-report.html`

### 4. API Testing – JSONPlaceholder

Used Postman to test the following HTTP methods:

| Method | Endpoint | Expected status |
|---|---|---:|
| GET | `/posts/1` | 200 |
| POST | `/posts` | 201 |
| PUT | `/posts/1` | 200 |
| DELETE | `/posts/1` | 200 |

- GET and POST responses were received and inspected.
- PUT showed 2/2 Postman tests passed.
- DELETE showed 2/2 Postman tests passed.
- Collection: `api-testing/postman-collection.json`
- Test documentation: `api-testing/api-test-cases.md`

## Setup

1. Clone the repository:

```cmd
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd web-api-test-automation
```

2. Create and activate a virtual environment:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

3. Install dependencies:

```cmd
pip install -r requirements.txt
```

4. Install the Playwright Chromium browser:

```cmd
playwright install chromium
```

## Running the Tests

Run Selenium tests:

```cmd
pytest selenium-automation/tests/ -v
```

Run Playwright tests and generate the HTML report:

```cmd
pytest playwright-automation/tests/ -v --browser chromium --html=reports/playwright-report.html --self-contained-html
```

## Test Credentials

SauceDemo standard user:

- Username: `standard_user`
- Password: `secret_sauce`

Use only the public demo environment for this practice project.

## Notes

- The project is intended for learning and portfolio demonstration.
- Test results reflect the executions completed during project development; results may vary if the public demo applications change.
- Do not commit the local `.venv` directory, secrets, or personal environment files.
