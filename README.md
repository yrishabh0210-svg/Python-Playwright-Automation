# SauceDemo Login Automation

Python Playwright + pytest + Page Object Model.

## Setup

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

pip install -r requirements.txt
playwright install chromium
```

## Run

```bash
pytest                         # all tests
pytest -m smoke                # smoke only
pytest --headed --slowmo 500   # watch the browser
pytest --screenshot=only-on-failure --tracing=retain-on-failure
```

## Expected result

6 tests pass (1 valid login + 5 negative cases).
