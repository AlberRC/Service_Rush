import pyxel
from constants.constants import (DISH_SPRITES, INGREDIENT_SPRITES, SPRITE_BANK,
                                 TILE_SIZE, COLOR_TRANSPARENT)

#Plate that holds ingredients or a finished preparation
class Dish:
    VALID_PREPARATIONS = (
        "gazpacho",
        "spanish omelette",
        "broken eggs with chorizo",
        "ruined",
    )

    def __init__(self):
        self.__ingredients = []
        self.__preparation = None

    #Returns copy of the ingredients on the dish to avoid aliasing
    @property
    def ingredients(self):
        return self.__ingredients[:]

    @property
    def preparation(self):
        return self.__preparation

    @preparation.setter
    def preparation(self, value: str):
        if value is not None and type(value) is not str:
            raise TypeError("Preparation has to be a string or None.")
        if value is not None and value not in self.VALID_PREPARATIONS:
            raise ValueError("Invalid preparation.")
        self.__preparation = value

    #True when the dish has neither ingredients nor a cooked preparation
    @property
    def is_empty(self):
        return len(self.__ingredients) == 0 and self.__preparation is None

    #True when the dish holds a valid preparation ready for delivery
    @property
    def is_ready_to_serve(self):
        return self.__preparation is not None and self.__preparation != "ruined"

    #True when at least one ingredient is on the dish
    @property
    def has_ingredients(self):
        return len(self.__ingredients) > 0

    #Appends a list of ingredients if the dish does not already hold a preparation
    def add_ingredients(self, ingredients) -> bool:
        if self.__preparation is not None:
            return False
        for ingredient in ingredients:
            self.__ingredients.append(ingredient)
        return True

    #Appends a single ingredient to the dish
    def add_ingredient(self, ingredient) -> bool:
        return self.add_ingredients([ingredient])

    #Removes and returns all ingredients currently on the dish
    def take_ingredients(self):
        ingredients = self.__ingredients[:]
        self.__ingredients = []
        return ingredients

    #Transfers all ingredients into another dish
    def pour_into(self, other) -> bool:
        if self.__preparation is not None or other.preparation is not None:
            return False
        return other.add_ingredients(self.take_ingredients())

    #Draws the plate and any ingredients resting on top
    def draw(self, px_x, px_y):
        if self.preparation is not None:
            u, v = DISH_SPRITES[self.preparation]
        else:
            u, v = DISH_SPRITES["empty"]
        pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)

        for ingredient in self.__ingredients:
            u, v = INGREDIENT_SPRITES[ingredient.name][ingredient.state]
            pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)