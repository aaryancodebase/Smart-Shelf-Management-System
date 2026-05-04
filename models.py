class Item:
    def __init__(self, name, weight_per_unit, current_weight, threshold):
        self.name = name
        self.weight_per_unit = weight_per_unit
        self.current_weight = current_weight
        self.threshold = threshold

    def get_item_count(self):
        return int(self.current_weight / self.weight_per_unit)

    def is_low_stock(self):
        return self.get_item_count() <= self.threshold