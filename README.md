# Automation Exercise Selenium Framework

A Selenium UI Automation Framework built with **Python**, **Pytest**, and the **Page Object Model (POM)** to automate test scenarios on the Automation Exercise website.

---

## Project Overview

This project demonstrates a clean and maintainable Selenium automation framework using modern automation best practices.

### Features

* Python + Selenium WebDriver
* Pytest Test Framework
* Page Object Model (POM)
* Configurable test execution using `config.ini`
* Reusable Base Page
* Driver Factory implementation
* Externalized test data
* Smoke and feature-based test markers
* WebDriver Manager integration
* Clean project structure

---

# Project Structure

```text
automation-exercise-framework/
│
├── config/
│   └── config.ini
│
├── pages/
│   ├── base_page.py
│   ├── home_page.py
│   ├── login_page.py
│   ├── product_details_page.py
│   └── products_page.py
│
├── test_data/
│   ├── credentials.py
│   └── search_data.py
│
├── tests/
│   ├── test_home_page.py
│   ├── test_login.py
│   └── test_products.py
│
├── utils/
│   ├── config_reader.py
│   └── driver_factory.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Test Scenarios Implemented

### Home

* Verify Home Page Title

### Login

* Valid Login
* Invalid Login
* Logout

### Products

* Open Products Page
* Verify Products are Displayed
* Search Existing Product
* Search Non-Existing Product
* View Product Details

---

# Installation

Clone the repository

```bash
git clone https://github.com/Barnaba1841/automation-exercise-framework.git
```

Move into the project directory

```bash
cd automation-exercise-framework
```

Create a virtual environment (recommended)

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies

```bash
pip install -r requirements.txt
```

---

# Configuration

Project configuration is stored in:

```text
config/config.ini
```

Example:

```ini
[DEFAULT]
base_url = https://automationexercise.com
browser = chrome
implicit_wait = 5
explicit_wait = 10
```

---

# Test Account Setup

This repository **does not contain personal login credentials**.

Before running the login tests:

1. Create a free account on **https://automationexercise.com**
2. Open:

```text
test_data/credentials.py
```

Replace:

```python
EMAIL = "youremail@gmail.com"
PASSWORD = "yourpassword"
```

with your own Automation Exercise account credentials.

If you verify the logged-in username in your tests, replace:

```text
Logged in as YourName
```

with your own username.

---

# Running Tests

Run all tests

```bash
pytest
```

Run only smoke tests

```bash
pytest -m smoke
```

Run login tests

```bash
pytest -m login
```

Run product tests

```bash
pytest -m products
```

Verbose mode

```bash
pytest -v
```

---

# Known Limitation

Automation Exercise occasionally displays **third-party Google advertisements** that may overlap the **View Product** link.

If this happens:

* Close the advertisement manually.
* Re-run the `test_view_product_details` test.

This behavior is caused by third-party advertisements on the website rather than the automation framework.

---

# Technologies Used

* Python
* Selenium WebDriver
* Pytest
* WebDriver Manager

---

# Future Improvements

* HTML Test Reports
* Screenshot Capture on Test Failure
* Cross-browser Support
* CI/CD Integration (GitHub Actions)
* Logging
* Data-driven Testing
* API Test Integration

---

# Author

**Barnaba Peddada**

GitHub:
https://github.com/Barnaba1841

---

Thank you for checking out this project!
