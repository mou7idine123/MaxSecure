from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    TextAreaField,
    SelectField,
    SubmitField
)
from wtforms.validators import (
    DataRequired,
    Length,
    EqualTo,
    Regexp
)


class RegisterForm(FlaskForm):
    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=50),
            Regexp(r"^[a-zA-Z0-9_]+$")
        ]
    )

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Length(max=254),
            Regexp(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=12, max=128)
        ]
    )

    confirm_password = PasswordField(
        "Confirm password",
        validators=[
            DataRequired(),
            EqualTo("password")
        ]
    )

    submit = SubmitField("Create account")


class LoginForm(FlaskForm):
    username = StringField(
        "Username",
        validators=[DataRequired(), Length(max=50)]
    )

    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(max=128)]
    )

    submit = SubmitField("Login")


class TicketForm(FlaskForm):
    title = StringField(
        "Title",
        validators=[
            DataRequired(),
            Length(min=5, max=150)
        ]
    )

    description = TextAreaField(
        "Description",
        validators=[
            DataRequired(),
            Length(min=10, max=5000)
        ]
    )

    submit = SubmitField("Create ticket")


class StatusForm(FlaskForm):
    status = SelectField(
        "Status",
        choices=[
            ("open", "Open"),
            ("in_progress", "In Progress"),
            ("closed", "Closed")
        ],
        validators=[DataRequired()]
    )

    submit = SubmitField("Update status")
