# ci-lab

A countdown to the GSoC 2027 proposal deadline: 30 March 2027, 18:00 UTC.

The code works. It has no CI. You will add it, break it, and fix it.

## Before you start

1. Press **Use this template** and create a public repository under your account.
2. Optional: clone it and run it on your laptop. You need Python 3.10 or newer (`python3 --version`). Older or none? Skip this and work in the browser.

macOS and Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ruff check .
pytest
```

Windows (PowerShell):

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m ruff check .
.venv\Scripts\python -m pytest
```

You should see `3 passed`.

## 1. Make it green

In the browser: **Add file**, **Create new file**, and type `.github/workflows/ci.yml` as the file name. Then type this (spaces, not tabs):

```yaml
name: CI

on:
  pull_request:
  push:
    branches: [main]

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.13"
      - run: pip install -r requirements.txt
      - run: ruff check .
      - run: pytest
```

Commit to `main`, then open the **Actions** tab.

Done when the run has a green tick and you have opened the `pytest` step and found `3 passed`.

## 2. Break it, then read it

In `countdown.py`, make `days_left` count today as a day:

```python
return max((DEADLINE - now).days + 1, 0)
```

Before you commit, guess: how many of the three tests will fail?

In the log, find the test name, the line, the value expected and the value produced. Undo the change.

Then add the line `import os` just above `from datetime import datetime, timezone` in `countdown.py` and commit. Which step fails? Did `pytest` run? Undo it.

## 3. Green on your laptop, red on your pull request

1. Edit `countdown.py` and add this at the end. When you commit, choose **Create a new branch for this commit and start a pull request**, and name the branch `deadline`.

```python
def deadline_on_your_clock():
    return DEADLINE.astimezone().strftime("%d %B, %H:%M")
```

2. Switch to the branch `deadline`, edit `test_countdown.py`, and commit to that branch. Put the import next to the other imports.

```python
from countdown import deadline_on_your_clock


def test_deadline_in_india():
    assert deadline_on_your_clock() == "30 March, 23:30"
```

3. Open the pull request and look at the failed check.
4. If you cloned the repo: `git fetch`, `git switch deadline`, `pytest`. Does it pass?
5. Explain the difference, then fix it in the code, not in the test's expected value. When the check is green, press **Merge**.

<details>
<summary>The fix (open after you have tried)</summary>

In `countdown.py`, import `timedelta` as well and name the time zone:

```python
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))


def deadline_on_your_clock():
    return DEADLINE.astimezone(IST).strftime("%d %B, %H:%M")
```

</details>

## 4. Ship it

Start from a green run on `main`: the deploy job waits for the tests.

Turn on Pages first: **Settings**, **Pages**, under **Build and deployment** set **Source** to **GitHub Actions**. The page then suggests some workflows. Do not press **Configure** on them.

Then add this under `jobs:` in `ci.yml`, at the same indentation as `test:`.

```yaml
  deploy:
    needs: test
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pages: write
      id-token: write
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - uses: actions/checkout@v7
      - run: python3 build.py
      - uses: actions/upload-pages-artifact@v5
        with:
          path: site
      - id: deployment
        uses: actions/deploy-pages@v5
```

Done when the link under the `deploy` job opens your countdown.

Note the "Built" time on the page. Now break a test and commit. In the run, `test` is red and `deploy` is skipped. Reload the page: has the time changed?

If `deploy` failed saying Pages is not enabled, turn it on as above, open the run, and press **Re-run jobs**, **Re-run failed jobs**.

## If you finish early

- The page says how many days were left when it was built. Rebuild it every morning by adding this under the existing `on:`. Cron times are UTC (this is about 07:13 in India) and runs can start late.

```yaml
  schedule:
    - cron: "43 1 * * *"
```
- Run the tests on Python 3.11 and 3.13 at once. Look up `strategy: matrix`.
- Open another pull request. Which jobs run on it, and which are skipped? Why?
