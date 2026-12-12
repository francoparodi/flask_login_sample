# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project adheres to [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed
- Python 3.11 or newer is required: WTForms 3.3 no longer supports 3.10.
- String enums use `enum.StrEnum`.

## [1.0.0] - 2026-12-12

### Added
- CSRF protection on every form, including the user management pages.
- `admin_required` decorator returning `403 Forbidden` to non-administrators.
- Safeguards: an administrator cannot delete or disable their own account and
  the last administrator cannot be demoted.
- Validation with WTForms for the user forms (email format, length limits,
  unique username and email).
- Custom 403 and 404 pages.
- `flask init-db [--drop] [--demo]` and `flask create-admin` CLI commands.
- Test suite (pytest) for models, authentication, user management, CLI and
  CSRF.
- Tooling: `pyproject.toml`, Ruff (lint and format), pre-commit hooks,
  EditorConfig, GitHub Actions CI and Dependabot.

### Changed
- Package renamed from `flaskr` to `login_sample` and split into `auth`,
  `main` and `users` blueprints.
- Models use SQLAlchemy 2.0 typed mappings; the role is an enum and the
  password column is named `password_hash`.
- Disabled accounts are rejected through Flask-Login's `is_active`.
- Logout is a `POST` request.
- RESTful URLs (`/users/<id>/edit`, `/users/<id>/delete`) instead of passing
  usernames in hidden fields.
- Database URL and secret key read from the environment; the default SQLite
  database lives in the Flask instance folder.
- Upgraded to Flask 3, Flask-SQLAlchemy 3, Flask-WTF 1.2 and Bootstrap 5;
  removed jQuery and DataTables.

### Fixed
- The edit form sent the password hash to the browser and re-hashed it when
  the form was submitted unchanged.
- The `next` parameter could redirect to an external site after login.
- A failed update redirected to a non-existent `/edit` URL.
- Non-admin users requesting admin pages received a `200` response.

### Removed
- `init-db.py`, replaced by the CLI commands; custom file logger in
  `/var/tmp`; unused dependencies (eventlet, waitress, ...).

## [0.1.0] - 2020-09-20

### Added
- First version: login with Flask-Login and SQLAlchemy, user management for
  administrators.

[Unreleased]: https://github.com/francoparodi/flask_login_sample/compare/v1.0.0...develop
[1.0.0]: https://github.com/francoparodi/flask_login_sample/compare/v0.1.0...v1.0.0
[0.1.0]: https://github.com/francoparodi/flask_login_sample/releases/tag/v0.1.0
