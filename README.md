# Full-Stack Python + Playwright QA Automation Framework

End-to-End, API, Accessibility (WCAG 2.2), and AI Guardrails test automation framework built with **Python**, **Pytest**, and **Playwright** following the **Page Object Model (POM)** design pattern.

## Tech Stack & Architecture

- **Language & Core:** Python 3.12, Pytest
- **Web UI Automation:** Playwright (Chromium, Firefox, WebKit), User-Facing Locators, Auto-waiting Assertions
- **Design Patterns:** Page Object Model (`pages/`), Fixtures with `yield` teardown (`tests/conftest.py`), Data-Driven Testing (`@pytest.mark.parametrize`), AAA (Arrange-Act-Assert)
- **API Testing:** Playwright `APIRequestContext` (CRUD & negative status code validations)
- **Accessibility (a11y):** Automated WCAG 2.2 scanning via `axe-core` (`axe-playwright-python`) with `@pytest.mark.xfail` tracking for known defects
- **AI QA:** LLM Guardrails testing (`utils/ai_bot_mock.py` — context grounding, Prompt Injection defense, token budget & boundary checks)
- **Reporting & CI/CD:** Allure Reports (`allure-pytest`) & GitHub Actions workflow (`.github/workflows/tests.yml`)

## Project Structure

```text
├── .github/workflows/
│   └── tests.yml              # GitHub Actions CI/CD pipeline
├── pages/                     # Page Object Model classes
│   ├── login_page.py
│   ├── inventory_page.py
│   └── checkout_page.py
├── tests/                     # Test suites grouped by Pytest markers
│   ├── conftest.py            # Shared fixtures (UI & API context with teardown)
│   ├── test_auth.py           # Smoke & parametrized negative login tests
│   ├── test_inventory.py      # Cart & E2E purchase flow tests
│   ├── test_api.py            # REST API CRUD & 404 negative tests
│   ├── test_accessibility.py  # WCAG 2.2 accessibility audit
│   └── test_ai_qa.py          # AI assistant guardrails & security tests
├── utils/
│   └── ai_bot_mock.py         # Simulated AI support assistant backend
├── pytest.ini                 # Pytest configuration & custom markers
└── requirements.txt           # Project dependencies
```

## How to Run Locally

1. **Clone the repository & activate virtual environment:**

   ```bash
   git clone https://github.com
   cd python-playwright-qa-framework
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. **Install dependencies & Chromium browser:**

   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

3. **Run tests by markers:**
   ```bash
   pytest                  # Run all tests (UI, API, a11y, AI)
   pytest -m smoke         # Run critical smoke suite
   pytest -m api           # Run REST API tests only
   pytest -m ai            # Run AI QA guardrails tests only
   ```
