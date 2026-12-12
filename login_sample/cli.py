"""``flask`` CLI commands."""

import click
from flask import Flask

from login_sample.extensions import db
from login_sample.models import Role, User

DEMO_USERS = (
    ("admin", "admin@example.com", Role.ADMIN, "admin123"),
    ("user", "user@example.com", Role.USER, "user1234"),
)


def register_commands(app: Flask) -> None:
    @app.cli.command("init-db")
    @click.option("--drop", is_flag=True, help="Drop existing tables first.")
    @click.option("--demo", is_flag=True, help="Create the demo admin and user accounts.")
    def init_db(drop: bool, demo: bool) -> None:
        """Create the database tables."""
        if drop:
            db.drop_all()
        db.create_all()
        if demo:
            for username, email, role, password in DEMO_USERS:
                if User.by_username(username) is None:
                    user = User(username=username, email=email, role=role, enabled=True)
                    user.set_password(password)
                    db.session.add(user)
            db.session.commit()
        click.echo("Database initialised.")

    @app.cli.command("create-admin")
    @click.argument("username")
    @click.argument("email")
    @click.password_option()
    def create_admin(username: str, email: str, password: str) -> None:
        """Create an administrator account."""
        user = User(username=username, email=email.lower(), role=Role.ADMIN, enabled=True)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        click.echo(f"Administrator {username} created.")
