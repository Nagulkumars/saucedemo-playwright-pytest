# SauceDemo Login Automation (Pytest + Playwright)

Automated end-to-end UI tests for the login workflow of [SauceDemo](https://www.saucedemo.com/) built using Python, Pytest, and Playwright.

## Tools Used
- Python
- Pytest
- Playwright

## Test Cases Covered
- **Valid Login (`test_valid_login`):** Verifies that valid credentials redirect to the inventory page and display the Products header.
- **Invalid Password (`test_invalid_password`):** Verifies that an error message appears when an incorrect password is entered.
- **Empty Fields (`test_empty_fields`):** Verifies that form validation triggers an error message when submitting empty fields.

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install pytest-playwright
   playwright install chromium