import random
import time
from database import insert_log

def simulate(items):
    while True:
        time.sleep(3)

        item = random.choice(items)

        change = random.choice([-1, 1])

        new_weight = item.current_weight + (change * item.weight_per_unit)

        if new_weight >= 0:
            item.current_weight = new_weight

        quantity = item.get_item_count()

        insert_log(item.name, quantity)

        print(f"{item.name} updated → {quantity} items")