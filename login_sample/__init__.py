"""Flask login sample: authentication and role-based user management."""

from __future__ import annotations

import os

from flask import Flask, render_template

from login_sample import auth, main, users
from login_sample.cli import register_commands
from login_sample.config import Config
from login_sample.extensions import csrf, db, login_manager

__version__ = "1.0.0"


def create_app(config: type[Config] = Config) -> Flask:
    """Application factory."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config)
    # The default SQLite database lives in the instance folder.
    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)
    csrf.init_app(app)
    login_manager.init_app(app)

    app.register_blueprint(auth.bp)
    app.register_blueprint(main.bp)
    app.register_blueprint(users.bp)
    register_commands(app)

    @app.errorhandler(403)
    def forbidden(_error):
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("errors/404.html"), 404

    return app
