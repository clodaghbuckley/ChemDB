from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        port=3307,
        user="root",
        password="password",
        database="chemdb"
    )
@app.route("/")
def home():

    conn = get_db_connection()
    
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM elements")
    elements = cursor.fetchall()

    conn.close()

    return render_template("index.html", elements=elements)


@app.route("/add", methods=["POST"])
def add_element():

    name = request.form["name"]
    symbol = request.form["symbol"]

    conn = get_db_connection()

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO elements (NAME, SYMBOL) VALUES (%s, %s)",
        (name, symbol)
    )

    conn.commit()
    conn.close()

    return redirect("/")
@app.route("/search")
def search():

    query = request.args.get("q", "")

    conn = get_db_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM elements WHERE NAME LIKE %s OR SYMBOL LIKE %s",
        (f"%{query}%", f"%{query}%")
    )

    elements = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        elements=elements
    )
@app.route("/element/<int:id>")
def element(id):

    conn = get_db_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM elements WHERE id = %s",
        (id,)
    )

    element = cursor.fetchone()

    conn.close()

    return render_template(
        "element.html",
        element=element
    )
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_element(id):

    conn = get_db_connection()
    
    cursor = conn.cursor()

    if request.method == "POST":

        name = request.form["name"]
        symbol = request.form["symbol"]

        cursor.execute(
            "UPDATE elements SET NAME = %s, SYMBOL = %s WHERE id = %s",
            (name, symbol, id)
        )

        conn.commit()
        conn.close()

        return redirect("/")

    cursor.execute(
        "SELECT * FROM elements WHERE id = %s",
        (id,)
    )

    element = cursor.fetchone()

    conn.close()

    return render_template(
        "edit.html",
        element=element
    )
@app.route("/delete/<int:id>")
def delete_element(id):

    conn = get_db_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM elements WHERE id= %s",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)