import sqlite3
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
DB_NAME = "coffee.db"


def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            origin TEXT NOT NULL,
            notes TEXT NOT NULL,
            votes INTEGER NOT NULL DEFAULT 0
        )
        """
    )

    # Seed initial menu items only if the table is empty
    count = conn.execute("SELECT COUNT(*) FROM coffees").fetchone()[0]
    if count == 0:
        seed_items = [
            ("Ethiopian Yirgacheffe", "Ethiopia", "Floral aroma, bright citrus & bergamot finish", 12),
            ("Colombian Supremo", "Colombia", "Balanced caramel sweetness with a nutty body", 9),
            ("Sumatra Mandheling", "Indonesia", "Earthy, full-bodied dark chocolate richness", 7),
            ("Filter Kaapi Royale", "Chikkamagaluru, India", "Bold chicory-kissed roast with velvety crema", 15),
            ("Cold Brew Nitro", "Single Origin Blend", "Smooth, low-acidity slow-steeped infusion", 10),
        ]
        conn.executemany(
            "INSERT INTO coffees (name, origin, notes, votes) VALUES (?, ?, ?, ?)",
            seed_items,
        )

    conn.commit()
    conn.close()


@app.route("/")
def index():
    return render_template("index.html")


# GET all coffee items sorted by vote count (highest first)
@app.route("/api/coffees", methods=["GET"])
def get_coffees():
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT id, name, origin, notes, votes FROM coffees ORDER BY votes DESC, id ASC"
    ).fetchall()
    conn.close()
    return jsonify({"coffees": [dict(r) for r in rows]}), 200


# POST vote: increment vote count directly in SQLite
@app.route("/api/coffees/<int:coffee_id>/vote", methods=["POST"])
def vote_coffee(coffee_id):
    conn = get_db_connection()
    cursor = conn.execute(
        "UPDATE coffees SET votes = votes + 1 WHERE id = ?",
        (coffee_id,),
    )
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Coffee item not found."}), 404

    conn.commit()
    updated = conn.execute(
        "SELECT id, name, origin, notes, votes FROM coffees WHERE id = ?",
        (coffee_id,),
    ).fetchone()
    conn.close()

    return jsonify({"coffee": dict(updated)}), 200


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
