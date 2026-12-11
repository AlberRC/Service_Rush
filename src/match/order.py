import pyxel
from match.recipe import Recipe
from match.ingredient import Ingredient
from constants.constants import (FPS, DISH_SPRITES, INGREDIENT_SPRITES, TILE_SPRITES,
                                 SPRITE_BANK, TILE_SIZE, COLOR_TRANSPARENT, COLOR_WHITE,
                                 COLOR_GREY, COLOR_GREEN, COLOR_ORANGE, COLOR_RED,
                                 COLOR_LIGHT_BLUE, CARD_WIDTH, CARD_TOP_HEIGHT,
                                 CARD_BOTTOM_HEIGHT, BAR_WIDTH, BAR_HEIGHT,
                                 CARD_DISH_X, CARD_DISH_Y, CARD_ING_STEP_X,
                                 CARD_ING_Y, CARD_CIRCLE_OFFSET_X,
                                 CARD_CIRCLE_OFFSET_Y, CARD_CIRCLE_RADIUS,
                                 CARD_EQUIP_X, CARD_EQUIP_Y, CARD_EQUIP_SRC_OFFSET,
                                 CARD_EQUIP_WIDTH, CARD_EQUIP_HEIGHT)

#Customer order ticket holding a recipe and its remaining countdown in frames
class Order:
    def __init__(self, recipe: Recipe):
        if not isinstance(recipe, Recipe):
            raise TypeError("Recipe must be a Recipe instance.")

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

    #Updates remaining frames
    @remaining_frames.setter
    def remaining_frames(self, value: int):
        if type(value) is not int:
            raise TypeError("Remaining frames must be an integer.")
        self.__remaining_frames = max(0, value)

    #Remaining time converted to whole seconds
    @property
    def remaining_seconds(self) -> int:
        return self.__remaining_frames // FPS

    #True when the order countdown reaches zero
    @property
    def is_expired(self) -> bool:
        return self.__remaining_frames <= 0

    #Draws a ticket fitting
    def draw(self, px_x, px_y):
        card_x = px_x + 1

        # Top white card (12px) and bottom light-blue card (20px)
        pyxel.rect(card_x, px_y, CARD_WIDTH, CARD_TOP_HEIGHT, COLOR_WHITE)
        pyxel.rect(card_x, px_y + CARD_TOP_HEIGHT, CARD_WIDTH, CARD_BOTTOM_HEIGHT, COLOR_LIGHT_BLUE)

        #Countdown progress bar at the top of the white card
        bar_x = card_x + 2
        bar_y = px_y + 1
        pyxel.rect(bar_x, bar_y, BAR_WIDTH, BAR_HEIGHT, COLOR_GREY)
        ratio = self.__remaining_frames / self.__total_frames
        filled_width = int(BAR_WIDTH * ratio)
        if ratio > 0.5:
            bar_color = COLOR_GREEN
        elif ratio > 0.25:
            bar_color = COLOR_ORANGE
        else:
            bar_color = COLOR_RED
        if filled_width > 0:
            pyxel.rect(bar_x, bar_y, filled_width, BAR_HEIGHT, bar_color)

        #Finished dish sprite centered on the white card
        dish_u, dish_v = DISH_SPRITES[self.recipe.name]
        pyxel.blt(card_x + CARD_DISH_X, px_y + CARD_DISH_Y, SPRITE_BANK,
                  dish_u, dish_v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)

        #Required ingredients in a horizontal row on the light-blue card
        ingredients = self.recipe.ingredients
        total_ing = len(ingredients)
        row_width = TILE_SIZE + (total_ing - 1) * CARD_ING_STEP_X
        start_x = card_x + (CARD_WIDTH - row_width) // 2

        for i in range(total_ing):
            ing_name = ingredients[i]
            if ing_name in Ingredient.CHOPPABLE_NAMES:
                ing_state = "chopped"
            else:
                ing_state = "raw"
            ing_x = start_x + i * CARD_ING_STEP_X
            ing_y = px_y + CARD_ING_Y

            #White circular badge behind each ingredient
            pyxel.circ(ing_x + CARD_CIRCLE_OFFSET_X, ing_y + CARD_CIRCLE_OFFSET_Y,
                       CARD_CIRCLE_RADIUS, COLOR_WHITE)
            ing_u, ing_v = INGREDIENT_SPRITES[ing_name][ing_state]
            pyxel.blt(ing_x, ing_y, SPRITE_BANK,
                      ing_u, ing_v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)

        #Final cooking station icon centered at the bottom of the ticket
        equip_u, equip_v = TILE_SPRITES[self.recipe.equipment]
        pyxel.blt(card_x + CARD_EQUIP_X, px_y + CARD_EQUIP_Y, SPRITE_BANK,
                  equip_u + CARD_EQUIP_SRC_OFFSET, equip_v + CARD_EQUIP_SRC_OFFSET,
                  CARD_EQUIP_WIDTH, CARD_EQUIP_HEIGHT, COLOR_TRANSPARENT)