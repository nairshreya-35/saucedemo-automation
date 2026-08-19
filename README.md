# SauceDemo Test Automation Suite

A Selenium + Python test automation suite built against [SauceDemo](https://www.saucedemo.com/), a demo e-commerce site made for practicing test automation.

## About this project

Built to apply and demonstrate practical QA automation skills — structured using the **Page Object Model (POM)** pattern, with positive, negative, and data-driven test coverage across login, cart/checkout, and product sorting.

## Project structure

saucedemo-automation/
├── pages/
│ ├── login_page.py # Login page locators and actions
│ ├── inventory_page.py # Products page locators and actions
│ └── checkout_page.py # Cart/checkout locators and actions
├── tests/
│ ├── test_login.py # Login: valid, invalid, locked-out, data-driven
│ ├── test_cart_checkout.py # Full purchase flow, cart, checkout validation
│ └── test_sorting.py # Price and name sorting
└── requirements.txt

## What's covered

- **Login**: valid login, wrong password, empty username, locked-out account, data-driven login across multiple users, logout
- **Cart & Checkout**: full end-to-end purchase flow, adding multiple items, required-field validation (first name, last name, zip code)
- **Sorting**: price low-to-high, name Z-to-A, with assertion-based validation (not hardcoded values)

## Running the tests

```bash
pip install -r requirements.txt
pytest -v -s
```

Run a single file:
```bash
pytest tests/test_login.py -v -s
```

## Notes

- Built using Firefox WebDriver
- Uses the Page Object Model to separate locators/actions from test logic — makes the suite easier to maintain if the site's UI changes