from match.dish import Dish
from stations.station import Station

#Unlimited plate stack station where chefs pick up clean empty dishes
class DishStack(Station):
    def __init__(self, row: int, column: int):
        super().__init__(row, column)

    #Gives a new empty dish to an empty-handed chef
    def interact(self, chef):
        if chef.held_dish is None:
            chef.held_dish = Dish()