"""Coffee Rating Application — VirtualWorks Task 4.

An application that displays a list of coffees where users can vote
using a button. Each click updates a vote count stored in a SQLite
database, so votes persist across restarts. This task introduces
database updates and backend logic handling.

Run:
    python -m venv .venv
    .venv/bin/pip install -r requirements.txt
    .venv/bin/python app.py
Then open http://127.0.0.1:5000
"""

import os
import sqlite3

from flask import Flask, g, render_template, request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "coffee.db")

app = Flask(__name__)

# The list of coffees. Seeded into the database on first run.
COFFEES = [
    ("Espresso", "Strong and bold, a single shot of pure coffee."),
    ("Cappuccino", "Espresso with steamed milk and a thick foam top."),
    ("Latte", "Smooth espresso with lots of steamed milk."),
    ("Mocha", "Espresso mixed with chocolate and steamed milk."),
    ("Americano", "Espresso diluted with hot water, like black coffee."),
    ("Cold Brew", "Coffee steeped in cold water for a smooth, mellow taste."),
]


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create the coffees table and seed it, if it is empty."""
    with app.app_context():
        db = get_db()
        db.execute(
            """CREATE TABLE IF NOT EXISTS coffees (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT NOT NULL UNIQUE,
                   description TEXT NOT NULL,
                   votes INTEGER NOT NULL DEFAULT 0
               )"""
        )
        for name, description in COFFEES:
            db.execute(
                "INSERT OR IGNORE INTO coffees (name, description, votes)"
                " VALUES (?, ?, 0)",
                (name, description),
            )
        db.commit()


def list_coffees():
    """All coffees, most-voted first, then alphabetically."""
    return get_db().execute(
        "SELECT * FROM coffees ORDER BY votes DESC, name ASC"
    ).fetchall()


@app.route("/")
def index():
    coffees = list_coffees()
    total_votes = sum(row["votes"] for row in coffees)
    return render_template("index.html", coffees=coffees,
                           total_votes=total_votes)


@app.route("/vote", methods=["POST"])
def vote():
    """Handle one Vote click: add 1 to that coffee's stored vote count."""
    try:
        coffee_id = int(request.form.get("coffee_id", ""))
    except (TypeError, ValueError):
        coffee_id = None

    db = get_db()
    row = None
    if coffee_id is not None:
        row = db.execute(
            "SELECT * FROM coffees WHERE id = ?", (coffee_id,)
        ).fetchone()

    if row is None:
        # Invalid coffee id: do not change anything, say so plainly.
        coffees = list_coffees()
        total_votes = sum(r["votes"] for r in coffees)
        return render_template(
            "index.html", coffees=coffees, total_votes=total_votes,
            error="That coffee does not exist, so no vote was counted.",
        ), 400

    db.execute(
        "UPDATE coffees SET votes = votes + 1 WHERE id = ?", (coffee_id,)
    )
    db.commit()

    coffees = list_coffees()
    total_votes = sum(r["votes"] for r in coffees)
    return render_template(
        "index.html", coffees=coffees, total_votes=total_votes,
        message=f"Thanks! Your vote for {row['name']} was counted.",
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
