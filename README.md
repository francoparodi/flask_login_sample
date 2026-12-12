# Flask Login Sample

[![CI](https://github.com/francoparodi/flask_login_sample/actions/workflows/ci.yml/badge.svg)](https://github.com/francoparodi/flask_login_sample/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A reference Flask application for session-based authentication and role-based
user management, built with Flask-Login, Flask-SQLAlchemy and Flask-WTF.

## Features

- Login and logout with "remember me", using the same error message for unknown
  users and wrong passwords so valid usernames are not revealed.
- Two roles: **admin** (manages users) and **user**.
- User management for administrators: create, edit, enable/disable, delete.
- Security defaults: hashed passwords, CSRF tokens on every form, `POST`-only
  state changes, `HttpOnly`/`SameSite` cookies, protection against open
  redirects through the `next` parameter, `403` for unauthorised access.
- Guard rails: administrators cannot delete or disable themselves and the last
  administrator cannot be demoted.

## Architecture

```
login_sample/
├── __init__.py      # application factory, error handlers
├── auth.py          # /login, /logout
├── main.py          # / (home page)
├── users.py         # /users/... (admin only) and the admin_required decorator
├── models.py        # User model (SQLAlchemy 2.0 typed mapping) and Role enum
├── forms.py         # WTForms definitions
├── cli.py           # flask init-db, flask create-admin
├── config.py        # configuration from environment variables
├── extensions.py    # db, csrf, login_manager
├── static/
└── templates/
tests/               # pytest suite
```

| Method     | Path                       | Access | Description             |
| ---------- | -------------------------- | ------ | ----------------------- |
| GET, POST  | `/login`                   | all    | Log in                  |
| POST       | `/logout`                  | users  | Log out                 |
| GET        | `/`                        | users  | Home page               |
| GET        | `/users/`                  | admin  | List users              |
| GET, POST  | `/users/new`               | admin  | Create a user           |
| GET, POST  | `/users/<id>/edit`         | admin  | Edit a user             |
| GET, POST  | `/users/<id>/delete`       | admin  | Confirm and delete      |

## Getting started

Requires Python 3.10 or later.

```sh
git clone https://github.com/francoparodi/flask_login_sample.git
cd flask_login_sample
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

flask --app login_sample init-db --demo
flask --app login_sample run --debug
```

`--demo` creates two accounts for local testing:

| Username | Password   | Role  |
| -------- | ---------- | ----- |
| admin    | `admin123` | admin |
| user     | `user1234` | user  |

For a real deployment create your own administrator instead:

```sh
flask --app login_sample init-db
flask --app login_sample create-admin <username> <email>
```

### Production

```sh
pip install -e ".[prod]"
export SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
gunicorn -w 2 -b 0.0.0.0:8080 wsgi:app
```

| Variable       | Default                          | Description                    |
| -------------- | -------------------------------- | ------------------------------ |
| `SECRET_KEY`   | random (sessions lost on restart)| Flask secret key.              |
| `DATABASE_URL` | `sqlite:///login_sample.db`      | SQLAlchemy database URL.       |

## Development

```sh
pre-commit install
pytest --cov
```

## License

Released under the [MIT License](LICENSE).
