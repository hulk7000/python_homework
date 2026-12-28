
from flask import Flask, render_template, request, redirect, url_for

from Database import initialize_database
from Get_Info import (
    add_contact,
    get_all_contacts,
    search_contact,
    update_contact,
    delete_contact,
    get_contact_by_id
)

app = Flask(__name__)

initialize_database()


@app.route("/")
def home():
    contacts = get_all_contacts()
    return render_template("index.html", contacts=contacts)


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        address = request.form["address"]
        phone = request.form["phone"]

        add_contact(name, address, phone)

        return redirect(url_for("home"))

    return render_template("add_contact.html")


@app.route("/search", methods=["GET", "POST"])
def search():
    contacts = []

    if request.method == "POST":
        name = request.form["name"]
        contacts = search_contact(name)

    return render_template("search.html", contacts=contacts)


@app.route("/edit/<int:contact_id>", methods=["GET", "POST"])
def edit(contact_id):
    contact = get_contact_by_id(contact_id)

    if contact is None:
        return "Contact not found", 404

    if request.method == "POST":
        name = request.form["name"]
        address = request.form["address"]
        phone = request.form["phone"]

        update_contact(contact_id, name, address, phone)

        return redirect(url_for("home"))

    return render_template("edit_contact.html", contact=contact)


@app.route("/delete/<int:contact_id>", methods=["POST"])
def delete(contact_id):
    delete_contact(contact_id)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
