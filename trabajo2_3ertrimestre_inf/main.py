from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_db_connection():
    con = sqlite3.connect("basesdedatos.bd")
    con.row_factory = sqlite3.Row
    return con

@app.route("/")
def index():
    con = get_db_connection()

    INSCRIPCIÓN_A_UN_TALLER = con.execute("""
        SELECT *
        FROM INSCRIPCIÓN_A_UN_TALLER
    """).fetchall()

    con.close()
    return render_template("index.html", inscripciones=INSCRIPCIÓN_A_UN_TALLER)

if __name__ == "__main__":
    app.run(debug=True)