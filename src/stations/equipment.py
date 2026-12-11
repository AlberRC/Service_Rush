import pyxel
from constants.constants import DISH_SPRITES, SPRITE_BANK, TILE_SIZE, COLOR_TRANSPARENT
from match.dish import Dish
from match.recipe import Recipe
from stations.ingredient_processor import IngredientProcessor

#Cooking station (blender or pan) that turns ready ingredients into a dish preparation
class Equipment(IngredientProcessor):
    VALID_TYPES = ("blender", "pan")

    def __init__(self, row: int, column: int, equipment_type: str, recipes: list):
        super().__init__(row, column)

        if type(equipment_type) is not str:
            raise TypeError("Equipment type has to be a string.")
        if equipment_type not in self.VALID_TYPES:
            raise ValueError("Invalid equipment type.")

        if type(recipes) is not list or len(recipes) == 0:
            raise ValueError("Recipes have to be a non-empty list.")
        for recipe in recipes:
            if not isinstance(recipe, Recipe):
                raise TypeError("All items in recipes have to be Recipe instances.")

        self.__equipment_type = equipment_type
        #Store a copy via slicing to prevent external aliasing
        self.__recipes = recipes[:]
        self.__preparation = None

    @property
    def equipment_type(self):
        return self.__equipment_type

    #Returns a copy of available recipes to avoid aliasing
    @property
    def recipes(self):
        return self.__recipes[:]

    @property
    def preparation(self):
        return self.__preparation

    #Validates that preparation is either None or a valid dish preparation name
    @preparation.setter
    def preparation(self, value):
        if value is not None and type(value) is not str:
            raise TypeError("Preparation must be a string or None.")
        if value is not None and value not in Dish.VALID_PREPARATIONS:
            raise ValueError("Invalid preparation.")
        self.__preparation = value

    #Processes a dish's ingredients into a matching recipe preparation or ruined food
    def cook(self, dish: Dish):
        ingredients = dish.take_ingredients()
        self.__preparation = "ruined"
        for recipe in self.__recipes:
            if recipe.matches(ingredients, self.__equipment_type):
                self.__preparation = recipe.name

    #Cooks ingredients from a dish when empty, or plates the ready preparation onto an empty dish
    def interact(self, chef):
        dish = chef.held_dish
        if dish is None:
            return
        if self.__preparation is None and dish.has_ingredients:
            self.cook(dish)
        elif self.__preparation is not None and dish.is_empty:
            dish.preparation = self.__preparation
            self.__preparation = None

    #Draws the finished preparation sprite
    def draw(self, px_x, px_y):
        if self.__preparation is not None:
            u, v = DISH_SPRITES[self.__preparation]
            pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)
        else:
            super().draw(px_x, px_y)