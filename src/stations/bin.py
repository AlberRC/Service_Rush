from stations.station import Station
from match.dish import Dish

#Trash station where chefs discard ingredients or prepared food from their plate
class Bin(Station):
    def __init__(self, row: int, column: int):
        super().__init__(row, column)

    #Empties the chef's carried dish by replacing it with a clean empty plate
    def interact(self, chef):
        if chef.held_dish is not None and not chef.held_dish.is_empty:
            chef.held_dish = Dish()