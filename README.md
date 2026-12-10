# QA Automation Portfolio

This repo is my hands-on lab for building Python and Playwright automation skills, alongside 10+ years of manual, API, and database testing. Starting with fundamentals and growing it into a full API and UI test framework.

## What's here

| Folder | What it tests |
|---|---|
| `api_tests/` | REST API tests with `requests`: [JSONPlaceholder](https://jsonplaceholder.typicode.com) (status codes, response data, 404 negative test) and DuckDuckGo's Instant Answer API |
| `ui_tests/` | Playwright browser test: logs into a demo banking site and verifies the dashboard by asserting key elements are visible (logo, main menu, and account actions like Add Account, Make Payment, View Statement, Request Increase, and Pay Now) |
| `unit_tests/` | Unit tests for an `Accumulator` class (in `stuff/`), using fixtures and a negative test for a read-only property |

### Highlights
- ✅ Positive and negative API tests (200 OK, 404 Not Found)
- ✅ Reusable `get()` helper that logs status codes and response bodies for easier debugging
- ✅ pytest **fixtures** for clean, repeatable setup
- ✅ Custom **markers** (`api`, `ui`, `duckduckgo`, `acme_bank`) to run groups of tests
- ✅ Playwright UI test with pytest-playwright, using multiple visibility assertions to confirm a successful login
- ✅ A known flaky third-party API marked `xfail` with a clear reason (DuckDuckGo returns 202 to scripted requests)

## How to run

```bash
pip install -r requirements.txt
playwright install
python -m pytest -v
```

Run by marker:
```bash
python -m pytest -m api -v
python -m pytest -m ui -v
```

Watch the UI test in a real browser, slowed down:
```bash
python -m pytest ui_tests --headed --slowmo 1000
```

HTML report:
```bash
python -m pytest -v --html=report.html
```

## Roadmap
- [x] Organize tests into `api_tests/`, `ui_tests/`, and `unit_tests/` folders
- [x] Add a Playwright UI test
- [ ] Add parametrized tests (`@pytest.mark.parametrize`)
- [ ] Add POST/PUT/DELETE API tests with request body validation
- [ ] Playwright page objects
- [ ] GitHub Actions to run tests automatically on every push

## Tools
Python · pytest · requests · Playwright · pytest-html · Git/GitHub

## Learning
- Test Automation University: Introduction to pytest (completed December 2026)
