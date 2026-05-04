from flask import Flask, render_template, request, redirect
from models import Item
from database import init_db, get_logs, insert_log
from graph import generate_graph

app = Flask(__name__)

items = [
    Item("Milk", 100, 1000, 3),
    Item("Bread", 50, 500, 3),
    Item("Eggs", 30, 300, 3),
    Item("Juice", 200, 1000, 3),
    Item("Rice", 500, 2000, 3),
    Item("Sugar", 200, 800, 3),
    Item("Salt", 100, 400, 3),
    Item("Soap", 150, 600, 3),
    Item("Shampoo", 250, 1000, 3),
    Item("Biscuits", 50, 300, 3),
    Item("Chips", 40, 200, 3),
]


@app.route("/")
def index():
    logs = get_logs()

    graphs = {}
    low_stock_items = []

    selected_item = request.args.get("item")

    for item in items:
        graphs[item.name] = generate_graph(item.name)

        if item.is_low_stock():
            low_stock_items.append(item.name)

    return render_template(
        "index.html",
        items=items,
        logs=logs,
        graphs=graphs,
        low_stock_items=low_stock_items,
        selected_item=selected_item
    )


@app.route("/update", methods=["POST"])
def update():
    item_name = request.form.get("item")
    action = request.form.get("action")

    for item in items:
        if item.name == item_name:
            if action == "add":
                item.current_weight += item.weight_per_unit
            elif action == "remove":
                new_weight = item.current_weight - item.weight_per_unit
                if new_weight >= 0:
                    item.current_weight = new_weight

            quantity = item.get_item_count()
            insert_log(item.name, quantity)

    return redirect("/")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)