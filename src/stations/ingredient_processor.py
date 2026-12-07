import pyxel
from constants.constants import INGREDIENT_SPRITES, SPRITE_BANK, TILE_SIZE, COLOR_TRANSPARENT
from stations.station import Station

#Base class for stations that hold and process ingredients
class IngredientProcessor(Station):
    def __init__(self, row, column):
        super().__init__(row, column)
        self.__ingredients = []

    @property
    def ingredients(self):
        return list(self.__ingredients)

    @property
    def is_empty(self):
        return len(self.__ingredients) == 0

    #Puts a list of ingredients in the station
    def add_ingredients(self, ingredients):
        for ingredient in ingredients:
            self.__ingredients.append(ingredient)

    #Takes all the ingredients out of the station and returns them
    def take_ingredients(self):
        ingredients = list(self.__ingredients)
        self.__ingredients = []
        return ingredients

    #Draws the ingredients that are in the station
    def draw(self, px_x, px_y):
        for ingredient in self.__ingredients:
            u, v = INGREDIENT_SPRITES[ingredient.name][ingredient.state]
            pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)
