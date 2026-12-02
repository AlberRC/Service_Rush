import pyxel
from constants.constants import (DISH_SPRITES, SPRITE_BANK, TILE_SIZE, COLOR_TRANSPARENT)

#Dish, that holds a list of ingredients and, once prepared, the preparation it became
class Dish:
    #All the possible preparations
    VALID_PREPARATIONS = (
        "gazpacho",
        "spanish omelette",
        "broken eggs with chorizo",
        "ruined"
    )

    def __init__(self):
        self.__ingredients = []
        self.__preparation = None

    @property
    def ingredients(self):
        return list(self.__ingredients)

    @property
    def preparation(self):
        return self.__preparation

    @preparation.setter
    def preparation(self, value: str):
        if value is not None and value not in self.VALID_PREPARATIONS:
            raise ValueError("Invalid preparation.")
        self.__preparation = value

    #A dish is empty is it has no ingredients, and you are not preparing anything
    @property
    def is_empty(self):
        return len(self.__ingredients) == 0 and self.__preparation is None

    #A dish is ready to serve it has prepared something and the dish is not ruined
    @property
    def is_ready_to_serve(self):
        return self.__preparation is not None and self.__preparation != "ruined"

    def draw(self, px_x, px_y):
        if self.preparation is not None:
            u, v  = DISH_SPRITES[self.preparation]
        else:
            u, v = DISH_SPRITES["empty"]
        pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)