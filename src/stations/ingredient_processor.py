import pyxel
from constants.constants import INGREDIENT_SPRITES, SPRITE_BANK, TILE_SIZE, COLOR_TRANSPARENT
from match.ingredient import Ingredient
from stations.station import Station

#Base station class for appliances that hold and process ingredients
class IngredientProcessor(Station):
    def __init__(self, row: int, column: int):
        super().__init__(row, column)
        self.__ingredients = []

    #Returns a copy of stored ingredients via slicing to avoid aliasing
    @property
    def ingredients(self):
        return self.__ingredients[:]

    #True when no ingredients are currently inside the station
    @property
    def is_empty(self):
        return len(self.__ingredients) == 0

    #Appends a list of Ingredient instances to the station
    def add_ingredients(self, ingredients):
        for ingredient in ingredients:
            if not isinstance(ingredient, Ingredient):
                raise TypeError("All items must be Ingredient instances.")
            self.__ingredients.append(ingredient)

    #Removes and returns all ingredients currently inside the station
    def take_ingredients(self):
        ingredients = self.__ingredients[:]
        self.__ingredients = []
        return ingredients

    #Draws the sprites of all ingredients currently placed in the station
    def draw(self, px_x, px_y):
        for ingredient in self.__ingredients:
            u, v = INGREDIENT_SPRITES[ingredient.name][ingredient.state]
            pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)