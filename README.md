# CST1510 – Coursework 2 (CW2)

Coursework 2 repository for **CST1510** by **Mikaeil Nikookar** (Middlesex University).
It holds the Weeks 8–12 work that builds the CW2 project step by step: external data and classes, bcrypt authentication, SQLite storage, a Streamlit dashboard, and AI and deployment.

## Contents

| Folder | Topic |
|---|---|
| `Week 8` | Pulling real data: web APIs, CSV from the web, regex, functions to a class |
| `Week 9` | Hashing and authentication: SHA-256, bcrypt, register/login, keeping secrets out of code |
| `Week 10` | SQL with SQLite: CRUD, placeholders, SQL injection, migrating data, packages |
| `Week 11` | Streamlit dashboard: widgets, session state, login forms, protected pages, layout |
| `Week 12` | AI and deployment: API keys, chat API, testing with pytest and mocks, deployment checks |

Each topic folder contains a `W..T.._walkthrough.ipynb` notebook (every *Your turn* and *Challenge* completed) and an `examples/` folder of runnable scripts. `LAB/` and `DEMO/` hold the lab notebook and the course demo project for that week.

## Installation

Requires **Python 3.10+**.

```bash
git clone https://github.com/mikaeilnikookar/CST1510CW2.git
cd CST1510CW2
python -m pip install -r requirements.txt
```

## How to run

| What | Command |
|---|---|
| a notebook | open it in VS Code or Jupyter and run the cells from the top |
| a Python example | `python run.py` from inside `Week 10/05 - Splitting Code into a Package/examples/01_a_tiny_package` |
| a Streamlit page | `streamlit run 01_your_first_app.py` from inside its `examples/` folder |
| the Week 12 demo app | `cd "Week 12/DEMO/project"` then `streamlit run main.py` |

The AI features are optional. To use them, set an `AI_API_KEY` environment variable or put it in `.streamlit/secrets.toml`. That file is listed in `.gitignore` and must never be committed.

> **SSL error with `requests` on Windows?** Antivirus HTTPS scanning (for example Avast) can cause `CERTIFICATE_VERIFY_FAILED`. The notebooks and `fetch_data.py` scripts already include the fix: just run `python -m pip install -r requirements.txt` (it installs `truststore`).

## Tests

```bash
cd "Week 12/03 - Testing Your App"
python -m pytest examples/01_pytest_basics.py examples/02_testing_without_the_real_network.py examples/03_tmp_path_and_a_fake_client.py -v
```

The Week 12 Topic 3 notebook also contains my own tests: `status_of` boundaries, a mocked AI client and `parse_line` edge cases.

## Security

- Passwords are hashed with **bcrypt** (salted, slow by design) and never stored in plain text.
- SQL queries use `?` **placeholders** to prevent SQL injection.
- Databases (`*.db`), user files and secrets are excluded by `.gitignore`.
