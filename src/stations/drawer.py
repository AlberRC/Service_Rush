from match.ingredient import Ingredient
from stations.station import Station
from constants.constants import (VALID_NAMES)

#Ingredient drawer station providing an unlimited supply of one raw ingredient
class Drawer(Station):
    def __init__(self, row: int, column: int, ingredient_name: str):
        super().__init__(row, column)
        if type(ingredient_name) is not str:
            raise TypeError("Ingredient name must be a string.")
        if ingredient_name not in VALID_NAMES:
            raise ValueError("Invalid drawer ingredient name.")
        self.__ingredient_name = ingredient_name

    @property
    def ingredient_name(self):
        return self.__ingredient_name

    #Adds a new raw ingredient from this drawer if the chef is holding a dish
    def interact(self, chef):
        if chef.held_dish is not None:
            chef.held_dish.add_ingredient(Ingredient(self.ingredient_name))