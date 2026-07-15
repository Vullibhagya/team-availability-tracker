from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("team.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS team(
        id INTEGER PRIMARY KEY,
        name TEXT,
        available INTEGER
    )
    """)

    cursor.execute("SELECT COUNT(*) FROM team")
    count = cursor.fetchone()[0]

    if count == 0:
        members = [
            (1, "Navya", 1),
            (2, "Rahul", 0),
            (3, "Priya", 1)
        ]
        cursor.executemany("INSERT INTO team VALUES(?,?,?)", members)

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/members")
def members():
    conn = sqlite3.connect("team.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM team")
    data = cursor.fetchall()

    conn.close()

    result = []

    for row in data:
        result.append({
            "id": row[0],
            "name": row[1],
            "available": bool(row[2])
        })

    return jsonify(result)

@app.route("/toggle", methods=["POST"])
def toggle():

    data = request.json

    conn = sqlite3.connect("team.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE team SET available=? WHERE id=?",
        (1 if data["available"] else 0, data["id"])
    )

    conn.commit()
    conn.close()

    return jsonify({"message":"Updated"})

if __name__ == "__main__":
    app.run(debug=True)