from match.ingredient import Ingredient
from stations.station import Station

#Station a specific kind of ingredient, depending on the name given when created
class Drawer(Station):
    def __init__(self, row, column, ingredient_name):
        super().__init__(row, column)
        self.__ingredient_name = None
        self.ingredient_name = ingredient_name

    @property
    def ingredient_name(self):
        return self.__ingredient_name

    @ingredient_name.setter
    def ingredient_name(self, value):
        self.__ingredient_name = value

    #A chef with a dish gets a new raw ingredient of this drawer in the dish
    def interact(self, chef):
        if chef.held_dish is not None:
            chef.held_dish.add_ingredient(Ingredient(self.ingredient_name))