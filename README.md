# Automation Exercise Framework

A beginner-friendly Selenium automation framework built using **Python**, **Pytest**, and the **Page Object Model (POM)**.

The purpose of this project is to learn and demonstrate industry-standard automation testing practices while keeping the framework simple, clean, and maintainable.

---

## Tech Stack

* Python
* Selenium WebDriver
* Pytest
* Page Object Model (POM)
* WebDriver Manager
* Git & GitHub

---

## Project Structure

```text
automation-exercise-framework/

├── config/
├── pages/
├── reports/
├── screenshots/
├── test_data/
├── tests/
├── utils/
│
├── conftest.py
├── pytest.ini
├── README.md
└── requirements.txt
```

---

## Features Implemented

* Framework setup
* Selenium WebDriver configuration
* Driver Factory
* Config Reader
* Pytest Fixtures
* Pytest Markers
* Page Object Model (POM)
* Home Page
* Login Page
* Valid Login Test

---

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/automation-exercise-framework.git
```

Navigate to the project:

```bash
cd automation-exercise-framework
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Test Account

Create an account at:

https://automationexercise.com

Then update the following file:

```text
test_data/users.py
```

Example:

```python
class TestUser:

    VALID_EMAIL = "your_email@example.com"
    VALID_PASSWORD = "your_password"

    INVALID_EMAIL = "invalid@example.com"
    INVALID_PASSWORD = "WrongPassword123"
```

---

## Run All Tests

```bash
pytest
```

---

## Run Login Tests

```bash
pytest -m login
```

---

## Run Smoke Tests

```bash
pytest -m smoke
```

---

## Current Project Status

* ✅ Framework setup completed
* ✅ Configuration management
* ✅ Driver Factory
* ✅ Base Page
* ✅ Home Page
* ✅ Login Page
* ✅ Valid Login automation

---

## Planned Features

* Invalid Login
* User Registration
* Logout
* Product Search
* Add to Cart
* Remove from Cart
* Contact Us
* Checkout
* HTML Reports
* Screenshots on Failure
* Logging
* Data-Driven Testing
* GitHub Actions (CI)

---

## Design Principles

* Clean Page Object Model
* Reusable components
* Minimal code duplication
* Readable test cases
* Modular framework design

---

## Learning Goals

This project is being developed step by step to understand:

* Selenium WebDriver
* Pytest
* Fixtures
* Markers
* Page Object Model
* Framework Design
* Python Best Practices
* Git & GitHub
* Test Automation Architecture

---

## Author

Barnaba Peddada
