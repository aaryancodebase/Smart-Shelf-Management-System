import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from database import get_item_history

def generate_graph(item_name):
    data = get_item_history(item_name)

    if not data:
        return None

    quantities = [row[0] for row in data]
    times = [row[1] for row in data]

    plt.figure()
    plt.plot(times, quantities, marker='o')
    plt.xticks(rotation=45)
    plt.xlabel("Time")
    plt.ylabel("Quantity")
    plt.title(f"{item_name} Usage Over Time")
    plt.tight_layout()

    # Ensure static folder exists
    if not os.path.exists("static"):
        os.makedirs("static")

    file_path = os.path.join("static", f"{item_name}.png")

    plt.savefig(file_path)
    plt.close()

    return file_path