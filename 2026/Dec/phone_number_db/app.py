
import os
import getpass
import click

from functools import wraps

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from flask_wtf.csrf import CSRFProtect

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from Database import (
    initialize_database,
    create_user,
    get_user_by_username,
    get_user_by_id,
    get_all_users
)

from Get_Info import (
    add_contact,
    get_all_contacts,
    search_contact,
    update_contact,
    delete_contact,
    get_contact_by_id
)


# =====================================
# FLASK CONFIGURATION
# =====================================

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")

if not app.config["SECRET_KEY"]:
    raise RuntimeError("SECRET_KEY is not configured.")

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

csrf = CSRFProtect(app)

initialize_database()


# =====================================
# LOGIN PROTECTION
# =====================================

def login_required(function):

    @wraps(function)
    def decorated_function(*args, **kwargs):

        username = session.get("username")

        if not username:
            return redirect(url_for("login"))

        user = get_user_by_username(username)

        if user is None:
            session.clear()
            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return decorated_function


# =====================================
# ADMIN PROTECTION
# =====================================

def admin_required(function):

    @wraps(function)
    def decorated_function(*args, **kwargs):

        username = session.get("username")

        if not username:
            return redirect(url_for("login"))

        user = get_user_by_username(username)

        if user is None:
            session.clear()
            return redirect(url_for("login"))

        if user["role"] != "admin":
            return "Access denied. Admins only.", 403

        return function(*args, **kwargs)

    return decorated_function


# =====================================
# LOGIN
# =====================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"].strip()
        password = request.form["password"]

        user = get_user_by_username(username)

        if user and check_password_hash(
            user["password"], password
        ):

            session.clear()
            session["username"] = user["username"]

            return redirect(url_for("home"))

        flash("Invalid username or password.")

    return render_template("login.html")


# =====================================
# PUBLIC REGISTRATION
# =====================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"].strip()
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if not username:
            flash("Username cannot be empty.")

        elif len(username) > 50:
            flash("Username cannot exceed 50 characters.")

        elif len(password) < 12:
            flash("Password must contain at least 12 characters.")

        elif password != confirm_password:
            flash("Passwords do not match.")

        else:

            success = create_user(
                username,
                generate_password_hash(password),
                "user"
            )

            if success:
                flash("Account created successfully! Please log in.")
                return redirect(url_for("login"))

            flash("Username already exists.")

    return render_template("register.html")


# =====================================
# LOGOUT
# =====================================

@app.route("/logout", methods=["POST"])
@login_required
def logout():

    session.clear()

    flash("Logged out successfully.")

    return redirect(url_for("login"))


# =====================================
# MANAGE USERS (ADMIN ONLY)
# =====================================

@app.route("/manage-users", methods=["GET", "POST"])
@admin_required
def manage_users():

    if request.method == "POST":

        username = request.form["username"].strip()
        password = request.form["password"]

        if not username:
            flash("Please enter a username.")

        elif len(username) > 50:
            flash("Username cannot exceed 50 characters.")

        elif len(password) < 12:
            flash("Password must contain at least 12 characters.")

        else:

            success = create_user(
                username,
                generate_password_hash(password),
                "user"
            )

            if success:
                flash("Account created successfully!")
            else:
                flash("Username already exists.")

        return redirect(url_for("manage_users"))

    users = get_all_users()

    return render_template(
        "manage_users.html",
        users=users
    )


# =====================================
# HOME PAGE
# =====================================

@app.route("/")
@login_required
def home():

    username = session["username"]

    contacts = get_all_contacts(username)

    return render_template(
        "index.html",
        contacts=contacts
    )


# =====================================
# ADD CONTACT
# =====================================

@app.route("/add", methods=["GET", "POST"])
@login_required
def add():

    username = session["username"]

    if request.method == "POST":

        name = request.form["name"]
        address = request.form["address"]
        phone = request.form["phone"]

        add_contact(
            username,
            name,
            address,
            phone
        )

        return redirect(url_for("home"))

    return render_template("add_contact.html")


# =====================================
# SEARCH CONTACT
# =====================================

@app.route("/search", methods=["GET", "POST"])
@login_required
def search():

    username = session["username"]

    contacts = []

    if request.method == "POST":

        name = request.form["name"]

        contacts = search_contact(
            username,
            name
        )

    return render_template(
        "search.html",
        contacts=contacts
    )


# =====================================
# EDIT CONTACT
# =====================================

@app.route("/edit/<int:contact_id>", methods=["GET", "POST"])
@login_required
def edit(contact_id):

    username = session["username"]

    contact = get_contact_by_id(
        username,
        contact_id
    )

    if contact is None:
        return "Contact not found", 404

    if request.method == "POST":

        name = request.form["name"]
        address = request.form["address"]
        phone = request.form["phone"]

        update_contact(
            username,
            contact_id,
            name,
            address,
            phone
        )

        return redirect(url_for("home"))

    return render_template(
        "edit_contact.html",
        contact=contact
    )


# =====================================
# DELETE CONTACT
# =====================================

@app.route("/delete/<int:contact_id>", methods=["POST"])
@login_required
def delete(contact_id):

    username = session["username"]

    delete_contact(
        username,
        contact_id
    )

    return redirect(url_for("home"))


# =====================================
# CREATE FIRST ADMIN ACCOUNT
# =====================================

@app.cli.command("create-admin")
def create_admin():

    username = click.prompt("Admin username").strip()

    password = getpass.getpass("Admin password: ")
    confirm = getpass.getpass("Confirm password: ")

    if not username:
        click.echo("Username cannot be empty.")
        return

    if len(username) > 50:
        click.echo("Username cannot exceed 50 characters.")
        return

    if len(password) < 12:
        click.echo("Password must be at least 12 characters.")
        return

    if password != confirm:
        click.echo("Passwords do not match.")
        return

    success = create_user(
        username,
        generate_password_hash(password),
        "admin"
    )

    if success:
        click.echo("Admin account created successfully!")
    else:
        click.echo("Username already exists.")


# =====================================
# RUN APPLICATION
# =====================================

if __name__ == "__main__":
    app.run()
