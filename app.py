from flask import Flask, jsonify, request, render_template
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path(__file__).with_name("team.db")

SAMPLE_MEMBERS = [
    ("Aarav Kumar", "Frontend Developer", 1),
    ("Meera S", "Backend Developer", 1),
    ("Kavin Raj", "UI/UX Designer", 0),
    ("Nila Devi", "QA Engineer", 1),
    ("Arjun P", "Project Manager", 0),
    ("Harini R", "Data Analyst", 1),
    ("Vikram M", "DevOps Engineer", 0),
    ("Ishita V", "Software Engineer", 1),
]

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                role TEXT NOT NULL,
                available INTEGER NOT NULL DEFAULT 0 CHECK (available IN (0, 1))
            )
        """)
        count = conn.execute("SELECT COUNT(*) FROM members").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO members (name, role, available) VALUES (?, ?, ?)",
                SAMPLE_MEMBERS
            )

def serialize_member(row):
    return {"id": row["id"], "name": row["name"], "role": row["role"],
            "available": bool(row["available"])}

@app.route("/")
def dashboard():
    return render_template("index.html")

@app.get("/members")
def get_members():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM members ORDER BY id").fetchall()
    members = [serialize_member(row) for row in rows]
    return jsonify({"members": members, "available_count": sum(m["available"] for m in members)})

@app.patch("/members/<int:member_id>")
def update_member(member_id):
    data = request.get_json(silent=True) or {}
    if "available" not in data or not isinstance(data["available"], bool):
        return jsonify({"error": "The available field must be true or false."}), 400

    with get_connection() as conn:
        cursor = conn.execute(
            "UPDATE members SET available = ? WHERE id = ?",
            (int(data["available"]), member_id)
        )
        if cursor.rowcount == 0:
            return jsonify({"error": "Member not found."}), 404
        row = conn.execute("SELECT * FROM members WHERE id = ?", (member_id,)).fetchone()

    return jsonify({"member": serialize_member(row), "message": "Availability saved."})

if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
