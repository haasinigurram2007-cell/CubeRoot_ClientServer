
from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database
def create_database():
    conn = sqlite3.connect("cube_root.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            input_number REAL,
            cube_root REAL
        )
    """)

    conn.commit()
    conn.close()


# Client-server communication
@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        number = float(request.form["number"])

        # Calculate cube root
        result = round(
    number ** (1/3) if number >= 0 else -((-number) ** (1/3)),
    4
)

        # Store data in database
        conn = sqlite3.connect("cube_root.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO results (input_number, cube_root) VALUES (?, ?)",
            (number, result)
        )

        conn.commit()
        conn.close()

    return render_template("index.html", result=result)


if __name__ == "__main__":
    create_database()
    app.run(debug=True)
