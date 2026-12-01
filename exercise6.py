import os
import sys

# The classes are inside the folders "src" and "stations", so we tell Python where to find them
BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "src"))
sys.path.insert(0, os.path.join(BASE, "stations"))

from constants import GAZPACHO_POINTS, GAZPACHO_PENALTY, GAZPACHO_TIME
from ingredient import Ingredient
from recipe import Recipe
from dish import Dish
from order import Order
from chef import Chef
from kitchen import Kitchen
from service_board import ServiceBoard
from game import Game
from drawer import Drawer
from dish_surface import DishSurface
from equipment import Equipment
from chopping_board import ChoppingBoard
from bin import Bin


def main():
    # Ingredient
    onion = Ingredient("onion")
    print("Ingredient:", onion.name, onion.state, onion.cooked)
    onion.state = "chopped"
    print("After chopping:", onion.state)

    # Recipe and Order
    gazpacho = Recipe("gazpacho", ["tomato", "onion"], "blender",
                      GAZPACHO_POINTS, GAZPACHO_PENALTY, GAZPACHO_TIME)
    order = Order(gazpacho)
    print("Order for:", order.recipe.name, "->", order.remaining_seconds, "seconds left")

    # Dish
    dish = Dish()
    print("Dish empty?", dish.is_empty)
    dish.preparation = "gazpacho"
    print("Dish ready to serve?", dish.is_ready_to_serve)

    # Chef (a chef can only carry a Dish)
    chef1 = Chef(1, 5, 2)
    chef2 = Chef(2, 5, 6)
    chef1.held_dish = dish
    print("Chef 1 carrying?", chef1.is_carrying)
    try:
        chef2.held_dish = "a spoon"
    except ValueError as error:
        print("Error caught:", error)

    # Stations
    drawer = Drawer(0, 0, "onion")
    surface = DishSurface(0, 3)
    pan = Equipment(8, 7, "pan")
    board = ChoppingBoard(0, 4)
    trash = Bin(4, 5)
    print("Drawer gives:", drawer.ingredient_name)
    print("Surface empty?", surface.is_empty)
    print("Pan equipment type:", pan.equipment_type)
    print("Board ingredients:", board.ingredients)
    print("Bin position:", trash.row, trash.column)

    # Kitchen, Service board and Game
    layout = [["floor", "floor"], ["floor", "floor"]]
    kitchen = Kitchen(layout, chef1, chef2, [gazpacho])
    service_board = ServiceBoard([gazpacho])
    service_board.orders.append(order)
    game = Game(service_board, kitchen)
    print("Game level:", game.service_board.level)
    print("Orders waiting:", len(game.service_board.orders))
    print("Chef 2 starts at:", game.kitchen.chef2.x, game.kitchen.chef2.y)


if __name__ == "__main__":
    main()
