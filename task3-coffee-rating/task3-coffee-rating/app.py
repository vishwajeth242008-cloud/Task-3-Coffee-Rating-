import sqlite3
from pathlib import Path
from flask import Flask, redirect, render_template, url_for

app = Flask(__name__)
DB = Path(__file__).with_name("coffee.db")
COFFEES = ["Ethiopian Yirgacheffe", "Sumatra Mandheling", "Cold Brew Nitro", "Vanilla Latte", "Mexican Chiapas"]

def connection():
    db = sqlite3.connect(DB); db.row_factory = sqlite3.Row; return db

def initialize():
    with connection() as db:
        db.execute("CREATE TABLE IF NOT EXISTS coffees (id INTEGER PRIMARY KEY, name TEXT UNIQUE, votes INTEGER DEFAULT 0)")
        for name in COFFEES: db.execute("INSERT OR IGNORE INTO coffees (name) VALUES (?)", (name,))

@app.get("/")
def index():
    with connection() as db: coffees = db.execute("SELECT * FROM coffees ORDER BY votes DESC, name").fetchall()
    return render_template("index.html", coffees=coffees)

@app.post("/vote/<int:coffee_id>")
def vote(coffee_id):
    with connection() as db: db.execute("UPDATE coffees SET votes = votes + 1 WHERE id = ?", (coffee_id,))
    return redirect(url_for("index"))

if __name__ == "__main__":
    initialize(); app.run(debug=True)
