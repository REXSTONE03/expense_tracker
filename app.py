
from flask import Flask, render_template, request, redirect, url_for
from datetime import date
from collections import defaultdict
import math

app = Flask(__name__)

# Temporary storage for expenses
expenses = []

# Available expense categories
CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Entertainment",
    "Other"
]


@app.route("/")
def home():

    # Calculate total expenses
    total = sum(
        expense["amount"]
        for expense in expenses
    )

    # Store category-wise and monthly totals
    category_totals = defaultdict(float)
    monthly_totals = defaultdict(float)

    for expense in expenses:

        category_totals[expense["category"]] += expense["amount"]

        monthly_totals[expense["month"]] += expense["amount"]

    # Category summary sorted alphabetically
    category_summary = [
        {
            "name": name,
            "total": amount
        }
        for name, amount in sorted(category_totals.items())
    ]

    # Monthly summary
    monthly_summary = [
        {
            "month": month,
            "total": amount
        }
        for month, amount in sorted(monthly_totals.items())
    ]

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        categories=CATEGORIES,
        category_summary=category_summary,
        monthly_summary=monthly_summary
    )


@app.route("/add", methods=["POST"])
def add_expense():

    name = request.form.get("name", "").strip()
    amount = request.form.get("amount", "")
    category = request.form.get("category", "Other")

    try:

        amount = float(amount)

        # Validate expense details
        if name and math.isfinite(amount) and amount > 0:

            if category not in CATEGORIES:
                category = "Other"

            today = date.today()

            expenses.append({
                "name": name,
                "amount": amount,
                "category": category,
                "date": today.strftime("%d %b %Y"),
                "month": today.strftime("%B %Y")
            })

    except ValueError:
        pass

    return redirect(url_for("home"))


@app.route("/delete/<int:index>", methods=["POST"])
def delete_expense(index):

    # Delete expense using its index
    if 0 <= index < len(expenses):
        expenses.pop(index)

    return redirect(url_for("home"))


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
