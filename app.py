
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

expenses = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Expense Tracker</title>
    <style>
        body {
            font-family: Arial;
            background: #f2f4f7;
            text-align: center;
            margin: 40px;
        }
        .container {
            background: white;
            padding: 25px;
            max-width: 500px;
            margin: auto;
            border-radius: 12px;
        }
        input, select, button {
            padding: 10px;
            margin: 8px;
        }
        button {
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
        }
        li {
            text-align: left;
            margin: 12px;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>Expense Tracker</h1>

    <h2>Total Expense: Rs. {{ total }}</h2>

    <form method="POST" action="/add">
        <input type="text" name="name"
               placeholder="Expense Name" required>

        <input type="number" name="amount"
               placeholder="Amount" min="0.01"
               step="0.01" required>

        <select name="category">
            <option>Food</option>
            <option>Travel</option>
            <option>Shopping</option>
            <option>Education</option>
            <option>Other</option>
        </select>

        <button type="submit">Add Expense</button>
    </form>

    <h2>My Expenses</h2>

    <ul>
    {% for expense in expenses %}
        <li>
            {{ expense.name }} -
            Rs. {{ expense.amount }} -
            {{ expense.category }}

            <a href="/delete/{{ expense.id }}">Delete</a>
        </li>
    {% endfor %}
    </ul>
</div>

</body>
</html>
"""

@app.route("/")
def home():
    total = sum(e["amount"] for e in expenses)

    return render_template_string(
        HTML,
        expenses=expenses,
        total=total
    )


@app.route("/add", methods=["POST"])
def add_expense():
    name = request.form.get("name", "").strip()
    category = request.form.get("category", "Other")

    try:
        amount = float(request.form.get("amount", 0))
    except ValueError:
        return "Invalid amount", 400

    if not name or amount <= 0:
        return "Enter valid expense details", 400

    expense = {
        "id": len(expenses) + 1,
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    return redirect("/")


@app.route("/delete/<int:expense_id>")
def delete_expense(expense_id):
    global expenses

    expenses = [
        e for e in expenses
        if e["id"] != expense_id
    ]

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
