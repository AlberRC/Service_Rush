from stations.station import Station
from match.dish import Dish

#Station where the chefs can throw away ingredients or dishes
class Bin(Station):
    def __init__(self, row, column):
        super().__init__(row, column)

    def interact(self, chef):
        if chef.held_dish is not None and not chef.held_dish.is_empty:
            chef.held_dish = Dish()