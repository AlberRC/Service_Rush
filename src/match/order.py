import pyxel
from match.recipe import Recipe
from constants.constants import (FPS, DISH_SPRITES, SPRITE_BANK, TILE_SIZE,
                                 COLOR_TRANSPARENT, COLOR_WHITE)


#Order of a recipe, made by a customer, with the time left to deliver it
class Order:
    def __init__(self, recipe: Recipe):
        self.__recipe = recipe
        self.__total_frames = recipe.time_limit * FPS
        self.__remaining_frames = self.__total_frames

    @property
    def recipe(self):
        return self.__recipe

    @property
    def total_frames(self):
        return self.__total_frames

    @property
    def remaining_frames(self):
        return self.__remaining_frames

    @remaining_frames.setter
    def remaining_frames(self, value: int):
        if type(value) != int:
            raise ValueError("Remaining frames has to be an integer.")
        self.__remaining_frames = max(0, value)

    @property
    def remaining_seconds(self) -> int:
        return self.__remaining_frames // FPS

    @property
    def is_expired(self) -> bool:
        return self.__remaining_frames <= 0

    def draw(self, px_x, px_y):
        u, v = DISH_SPRITES[self.recipe.name]
        pyxel.blt(px_x + 2, px_y + 2, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)
        pyxel.text(px_x + 4, px_y + 20, str(self.remaining_seconds) + "s", COLOR_WHITE)
