# codeql-practice

A tiny Flask invoice tracker, built only to practise reading GitHub code scanning (CodeQL) alerts.

**This code is intentionally insecure. Do not deploy it or copy it into a real project.**

Some routes are written the wrong way on purpose, and a few are written the right way, so the alerts can be compared with code that does not get flagged.

## Run locally (optional)

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

---
jscripted.com - Mohamed Wahshey
