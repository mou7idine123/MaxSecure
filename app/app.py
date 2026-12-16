import logging

import psycopg

from werkzeug.middleware.proxy_fix import ProxyFix

from functools import wraps

from flask import (
    Flask,
    render_template,
    redirect,
    url_for,
    flash,
    request,
    abort,
    jsonify
)

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)

from flask_wtf.csrf import CSRFProtect
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from config import Config
from database import get_db_connection
from models import User
from forms import (
    RegisterForm,
    LoginForm,
    TicketForm,
    StatusForm
)


app = Flask(__name__)
app.config.from_object(Config)

app.wsgi_app = ProxyFix(
    app.wsgi_app,
    x_for=1,
    x_proto=1
)

csrf = CSRFProtect(app)

login_manager = LoginManager(app)
login_manager.login_view = "login"

logging.basicConfig(level=logging.INFO)


# =====================================
# USER MANAGEMENT
# =====================================

@login_manager.user_loader
def load_user(user_id):
    try:
        user_id = int(user_id)
    except (ValueError, TypeError):
        return None

    with get_db_connection() as conn:
        user = conn.execute(
            """
            SELECT id, username, email, role, is_active
            FROM users
            WHERE id = %s
            """,
            (user_id,)
        ).fetchone()

    if user and user["is_active"]:
        return User(**user)

    return None


# =====================================
# ROLE-BASED ACCESS CONTROL
# =====================================

def admin_required(func):
    @wraps(func)
    @login_required
    def wrapper(*args, **kwargs):

        if not current_user.is_admin:
            log_security_event(
                "unauthorized_admin_access",
                current_user.id
            )
            abort(403)

        return func(*args, **kwargs)

    return wrapper


# =====================================
# SECURITY EVENT LOGGING
# =====================================

def log_security_event(event_type, user_id=None):
    app.logger.info(
        "event=%s user_id=%s source=%s",
        event_type,
        user_id,
        request.remote_addr
    )

    try:
        with get_db_connection() as conn:
            conn.execute(
                """
                INSERT INTO security_events
                (user_id, event_type, source_ip)
                VALUES (%s, %s, %s)
                """,
                (
                    user_id,
                    event_type,
                    request.remote_addr
                )
            )

    except psycopg.Error:
        app.logger.error(
            "Unable to persist security event"
        )


# =====================================
# PUBLIC ROUTES
# =====================================

@app.route("/")
def index():
    return render_template("index.html")


# =====================================
# REGISTRATION
# =====================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = RegisterForm()

    if form.validate_on_submit():

        username = form.username.data.strip().lower()
        email = form.email.data.strip().lower()

        password_hash = generate_password_hash(
            form.password.data,
            method="scrypt"
        )

        try:
            with get_db_connection() as conn:
                user = conn.execute(
                    """
                    INSERT INTO users
                    (username, email, password_hash, role)
                    VALUES (%s, %s, %s, 'user')
                    RETURNING id
                    """,
                    (username, email, password_hash)
                ).fetchone()

        except psycopg.errors.UniqueViolation:
            flash(
                "Unable to create account.",
                "danger"
            )
            return render_template(
                "register.html", form=form
            )

        log_security_event(
            "registration_success",
            user["id"]
        )

        flash("Account created successfully.", "success")

        return redirect(url_for("login"))

    return render_template(
        "register.html",
        form=form
    )


# =====================================
# AUTHENTICATION
# =====================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = LoginForm()

    if form.validate_on_submit():

        username = form.username.data.strip().lower()

        with get_db_connection() as conn:
            user = conn.execute(
                """
                SELECT *
                FROM users
                WHERE username = %s
                """,
                (username,)
            ).fetchone()

        if (
            user
            and user["is_active"]
            and check_password_hash(
                user["password_hash"],
                form.password.data
            )
        ):

            account = User(
                id=user["id"],
                username=user["username"],
                email=user["email"],
                role=user["role"],
                is_active=user["is_active"]
            )

            login_user(account)

            log_security_event(
                "login_success",
                account.id
            )

            return redirect(url_for("dashboard"))

        log_security_event("login_failure")

        flash("Invalid credentials.", "danger")

    return render_template(
        "login.html",
        form=form
    )


@app.post("/logout")
@login_required
def logout():

    log_security_event(
        "logout",
        current_user.id
    )

    logout_user()

    return redirect(url_for("index"))


# =====================================
# USER DASHBOARD
# =====================================

@app.route("/dashboard")
@login_required
def dashboard():

    with get_db_connection() as conn:
        tickets = conn.execute(
            """
            SELECT *
            FROM tickets
            WHERE user_id = %s
            ORDER BY created_at DESC
            """,
            (current_user.id,)
        ).fetchall()

    return render_template(
        "dashboard.html",
        tickets=tickets
    )


# =====================================
# TICKET CREATION
# =====================================

@app.route("/tickets/new", methods=["GET", "POST"])
@login_required
def create_ticket():

    form = TicketForm()

    if form.validate_on_submit():

        with get_db_connection() as conn:
            conn.execute(
                """
                INSERT INTO tickets
                (user_id, title, description)
                VALUES (%s, %s, %s)
                """,
                (
                    current_user.id,
                    form.title.data.strip(),
                    form.description.data.strip()
                )
            )

        log_security_event(
            "ticket_created",
            current_user.id
        )

        flash("Ticket created.", "success")

        return redirect(url_for("dashboard"))

    return render_template(
        "ticket_form.html",
        form=form
    )


# =====================================
# TICKET DETAILS
# =====================================

@app.route("/tickets/<int:ticket_id>")
@login_required
def view_ticket(ticket_id):

    with get_db_connection() as conn:
        ticket = conn.execute(
            """
            SELECT *
            FROM tickets
            WHERE id = %s
            """,
            (ticket_id,)
        ).fetchone()

    if ticket is None:
        abort(404)

    if (
        ticket["user_id"] != current_user.id
        and not current_user.is_admin
    ):
        log_security_event(
            "unauthorized_ticket_access",
            current_user.id
        )

        abort(404)

    return render_template(
        "ticket.html",
        ticket=ticket
    )


# =====================================
# ADMIN DASHBOARD
# =====================================

@app.route("/admin")
@admin_required
def admin_dashboard():

    with get_db_connection() as conn:

        users = conn.execute(
            """
            SELECT id, username, email,
                   role, is_active, created_at
            FROM users
            ORDER BY created_at DESC
            LIMIT 100
            """
        ).fetchall()

        tickets = conn.execute(
            """
            SELECT tickets.*, users.username
            FROM tickets
            JOIN users
            ON tickets.user_id = users.id
            ORDER BY tickets.created_at DESC
            LIMIT 100
            """
        ).fetchall()

        events = conn.execute(
            """
            SELECT *
            FROM security_events
            ORDER BY created_at DESC
            LIMIT 100
            """
        ).fetchall()

    return render_template(
        "admin.html",
        users=users,
        tickets=tickets,
        events=events,
        status_form=StatusForm()
    )


@app.post("/admin/tickets/<int:ticket_id>/status")
@admin_required
def update_ticket(ticket_id):

    form = StatusForm()

    if not form.validate_on_submit():
        abort(400)

    with get_db_connection() as conn:

        result = conn.execute(
            """
            UPDATE tickets
            SET status = %s
            WHERE id = %s
            RETURNING id
            """,
            (form.status.data, ticket_id)
        ).fetchone()

    if result is None:
        abort(404)

    log_security_event(
        "ticket_status_updated",
        current_user.id
    )

    return redirect(url_for("admin_dashboard"))


# =====================================
# HEALTH CHECK API
# =====================================

@app.get("/api/health")
def health():

    try:
        with get_db_connection() as conn:
            conn.execute("SELECT 1").fetchone()

        return jsonify({
            "status": "healthy",
            "database": "connected"
        }), 200

    except psycopg.Error:
        return jsonify({
            "status": "unavailable"
        }), 503
