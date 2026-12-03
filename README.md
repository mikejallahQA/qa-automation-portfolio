# QA Automation Portfolio

Hands-on test automation work by Mike Jallah, a QA professional with 10+ years of experience in manual, API, and database testing across financial services, fintech, and enterprise applications.

This repo is my hands-on lab for building Python and Playwright automation skills, alongside 10+ years of manual, API, and database testing. Starting with fundamentals and growing it into a full API and UI test framework.

## What's here

| File | What it tests |
|---|---|
| `test_api.py` | REST API tests against [JSONPlaceholder](https://jsonplaceholder.typicode.com) using `requests` |
| `test_accum.py` | Unit tests for a small `Accumulator` class (in `stuff/`), including fixtures and a negative test |

### API tests include
- ✅ Positive test: a valid post returns **200 OK**
- ✅ Response validation: the post has a non-empty **title**
- ✅ Negative test: a missing post returns **404 Not Found**
- A reusable `get()` helper that logs the request, status code, and response body for easier debugging

## How to run

```bash
pip install pytest requests
python -m pytest -v
```

Run a single file:
```bash
python -m pytest test_api.py -v
```

## Roadmap
- [ ] Organize tests into `api_tests/` and `unit_tests/` folders
- [ ] Add parametrized tests (`@pytest.mark.parametrize`)
- [ ] Add POST/PUT/DELETE API tests with request body validation
- [ ] Playwright (TypeScript) UI tests with page objects
- [ ] GitHub Actions to run tests automatically on every push

## Tools
Python · pytest · requests · Git/GitHub
