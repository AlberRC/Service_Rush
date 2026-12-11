import pyxel

from constants.constants import (CHEF1_START_ROW, CHEF1_START_COL, CHEF2_START_ROW,
                                 CHEF2_START_COL, LAYOUT_LEVEL, SCREEN_WIDTH,
                                 SCREEN_HEIGHT, FPS, GAZPACHO_POINTS, GAZPACHO_PENALTY,
                                 GAZPACHO_TIME, OMELETTE_POINTS, OMELETTE_PENALTY,
                                 OMELETTE_TIME, BROKEN_EGGS_POINTS, BROKEN_EGGS_PENALTY,
                                 BROKEN_EGGS_TIME)
from match.chef import Chef
from match.recipe import Recipe
from match.kitchen import Kitchen
from match.service_board import ServiceBoard
from match.game import Game

if __name__ == "__main__":
    #Initialize Pyxel display window and load sprite sheet
    pyxel.init(SCREEN_WIDTH, SCREEN_HEIGHT, title="Service Rush", fps=FPS, display_scale=4)
    pyxel.load("sprites/service_rush.pyxres")

    #Define the available menu recipes
    recipes = [
        Recipe("gazpacho", ["tomato", "onion"], "blender",
               GAZPACHO_POINTS, GAZPACHO_PENALTY, GAZPACHO_TIME),
        Recipe("spanish omelette", ["potato", "egg", "onion"], "pan",
               OMELETTE_POINTS, OMELETTE_PENALTY, OMELETTE_TIME),
        Recipe("broken eggs with chorizo", ["potato", "chorizo", "egg"], "pan",
               BROKEN_EGGS_POINTS, BROKEN_EGGS_PENALTY, BROKEN_EGGS_TIME),
    ]

    #Instantiate both chefs at their starting positions
    chef1 = Chef(1, CHEF1_START_COL, CHEF1_START_ROW)
    chef2 = Chef(2, CHEF2_START_COL, CHEF2_START_ROW, "up")

    #Create the match board, kitchen environment, and main game controller
    service_board = ServiceBoard(recipes)
    kitchen = Kitchen(LAYOUT_LEVEL, chef1, chef2, recipes, service_board)
    game = Game(service_board, kitchen)

    #Start the main Pyxel game loop
    pyxel.run(game.update, game.draw)