from match.dish import Dish
from stations.station import Station

#Station where the chefs can pick up clean dishes
class DishStack(Station):
    def __init__(self, row, column):
        super().__init__(row, column)

    #An empty-handed chef takes a new empty dish
    def interact(self, chef):
        if chef.held_dish is None:
            chef.held_dish = Dish()