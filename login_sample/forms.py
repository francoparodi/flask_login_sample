"""WTForms definitions. Every form carries a CSRF token through Flask-WTF."""

from flask_wtf import FlaskForm
from wtforms import (
    BooleanField,
    EmailField,
    PasswordField,
    SelectChoice,
    SelectField,
    StringField,
    SubmitField,
)
from wtforms.validators import DataRequired, Email, Length, Optional

from login_sample.models import Role

ROLE_CHOICES = [SelectChoice(role.value, role.value.title()) for role in Role]


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    remember_me = BooleanField("Remember me")
    submit = SubmitField("Log in")


class UserForm(FlaskForm):
    """Create or edit a user.

    The password is required when creating a user; when editing, leaving it
    blank keeps the current one. The existing hash is never sent to the page.
    """

    username = StringField("Username", validators=[DataRequired(), Length(max=50)])
    email = EmailField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    password = PasswordField("Password", validators=[Optional(), Length(min=8, max=128)])
    role = SelectField("Role", choices=ROLE_CHOICES, default=Role.USER.value)
    enabled = BooleanField("Enabled", default=True)
    submit = SubmitField("Save")


class ConfirmForm(FlaskForm):
    """Empty form used for confirmations: it only carries the CSRF token."""

    submit = SubmitField("Confirm")
