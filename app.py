from flask import Flask, render_template, request, redirect, jsonify
from database import get_db_connection, create_table

app = Flask(__name__)

create_table()



@app.route("/")
def home():

    connection = get_db_connection()

    expenses = connection.execute(
        "SELECT * FROM expenses ORDER BY date DESC, id DESC"
    ).fetchall()

    total = connection.execute(
        "SELECT SUM(amount) FROM expenses"
    ).fetchone()[0]

    count = connection.execute(
        "SELECT COUNT(*) FROM expenses"
    ).fetchone()[0]

    monthly_total = connection.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE strftime('%Y-%m', date) = strftime('%Y-%m', 'now')
    """).fetchone()[0]

    connection.close()

    return render_template(
        "index.html",
        expenses=expenses,
        total=total or 0,
        count=count,
        monthly_total=monthly_total or 0
    )



@app.route("/add", methods=["POST"])
def add_expense():

    title = request.form.get("title", "").strip()
    amount = request.form.get("amount", "").strip()
    category = request.form.get("category", "")
    date = request.form.get("date", "")
    description = request.form.get("description", "").strip()

    try:
        amount = float(amount)
    except ValueError:
        return "Invalid amount", 400

    if not title or amount <= 0 or not category or not date:
        return "Please enter valid expense details", 400

    connection = get_db_connection()

    connection.execute("""
        INSERT INTO expenses (title, amount, category, date, description)
        VALUES (?, ?, ?, ?, ?)
    """, (title, amount, category, date, description))

    connection.commit()
    connection.close()

    return redirect("/")



@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):

    connection = get_db_connection()

    connection.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()
    connection.close()

    return redirect("/")



@app.route("/edit/<int:expense_id>", methods=["POST"])
def edit_expense(expense_id):

    title = request.form.get("title", "").strip()
    amount = request.form.get("amount", "").strip()
    category = request.form.get("category", "")
    date = request.form.get("date", "")
    description = request.form.get("description", "").strip()

    try:
        amount = float(amount)
    except ValueError:
        return "Invalid amount", 400

    if not title or amount <= 0 or not category or not date:
        return "Please enter valid expense details", 400

    connection = get_db_connection()

    connection.execute("""
        UPDATE expenses
        SET title = ?, amount = ?, category = ?, date = ?, description = ?
        WHERE id = ?
    """, (title, amount, category, date, description, expense_id))

    connection.commit()
    connection.close()

    return redirect("/")



@app.route("/chart-data")
def chart_data():

    connection = get_db_connection()

    data = connection.execute("""
        SELECT category, SUM(amount) AS total
        FROM expenses
        GROUP BY category
    """).fetchall()

    connection.close()

    return jsonify([
        {"category": row["category"], "total": row["total"]}
        for row in data
    ])


if __name__ == "__main__":
    app.run(debug=True)