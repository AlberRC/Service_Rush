import pyxel
from constants.constants import (DRAWER_NAMES, SERVICE_BOARD_HEIGHT, GRID_ROWS,
                                 GRID_COLS, TILE_SIZE, TILE_SPRITES, SPRITE_BANK,
                                 DISH_SPRITES, COLOR_TRANSPARENT, INGREDIENT_SPRITES,
                                 WALKABLE_TILE, MOVE_HOLD_FRAMES, MOVE_REPEAT_FRAMES)
from stations.drawer import Drawer
from stations.chopping_board import ChoppingBoard
from stations.equipment import Equipment
from stations.dish_surface import DishSurface
from stations.delivery_counter import DeliveryCounter
from stations.dish_stack import DishStack
from stations.bin import Bin


#Returns the station that matches a tile name, or None if the tile has no station
def create_station(name: str, row: int, column: int):
    if name in DRAWER_NAMES:
        return Drawer(row, column, name)
    if name == "board":
        return ChoppingBoard(row, column)
    if name == "blender" or name == "pan":
        return Equipment(row, column, name)
    if name == "worktop" or name == "pass":
        return DishSurface(row, column)
    if name == "serve":
        return DeliveryCounter(row, column)
    if name == "plates":
        return DishStack(row, column)
    if name == "bin":
        return Bin(row, column)
    return None

def draw_station(station, px_x, px_y):
    if type(station) == DishSurface and station.content is not None:
        station.content.draw(px_x, px_y)
    elif type(station) == Equipment and station.preparation is not None:
        u, v = DISH_SPRITES[station.preparation]
        pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)
    elif ((type(station) == ChoppingBoard or type(station) == Equipment) and (
        len(station.ingredients) > 0)):
        for ingredient in station.ingredients:
            u, v = INGREDIENT_SPRITES[ingredient.name][ingredient.state]
            pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)


#Kitchen of the game, it groups the layout, the stations, the two chefs, and the available recipes
class Kitchen:
    def __init__(self, layout, chef1, chef2, recipes):
        self.__layout = layout
        self.__recipes = recipes
        self.__chef1 = chef1
        self.__chef2 = chef2
        #Grid with the same size as the layout, it holds a station object or None (floor and wall)
        self.__stations = []
        self.build_stations()

    @property
    def layout(self):
        return self.__layout

    @property
    def stations(self):
        return self.__stations

    @property
    def recipes(self):
        return self.__recipes

    @property
    def chef1(self):
        return self.__chef1

    @property
    def chef2(self):
        return self.__chef2

    #Reads the layout and creates one station object for each tile that needs it
    def build_stations(self):
        self.__stations = []
        for row in range(len(self.__layout)):
            station_row = []
            for column in range(len(self.__layout[row])):
                name = self.__layout[row][column]
                station_row.append(create_station(name, row, column))
            self.__stations.append(station_row)

    #Returns the station at a tile, or None if it is floor, wall or outside the grid
    def get_station(self, row: int, column: int):
        if row < 0 or row >= len(self.__stations):
            return None
        if column < 0 or column >= len(self.__stations[row]):
            return None
        return self.__stations[row][column]

    def draw(self):
        for row in range(GRID_ROWS):
            for col in range(GRID_COLS):
                px_x = col * TILE_SIZE
                px_y = SERVICE_BOARD_HEIGHT + row * TILE_SIZE
                tile_name = self.__layout[row][col]

                u, v = TILE_SPRITES[tile_name]
                pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)

                station = self.get_station(row, col)
                draw_station(station, px_x, px_y)

        self.__chef1.draw()
        self.__chef2.draw()

    def is_walkable(self, row, col):
        if row < 0 or row >= GRID_ROWS or col < 0 or  col >= GRID_COLS:
            return False
        return self.__layout[row][col] == WALKABLE_TILE

    def move_chef(self, chef, direction):
        chef.facing = direction
        target_row = chef.y
        target_col = chef.x

        if direction == "up":
            target_row = target_row - 1
        elif direction == "down":
            target_row = target_row + 1
        elif direction == "left":
            target_col = target_col - 1
        elif direction == "right":
            target_col = target_col + 1

        if self.is_walkable(target_row, target_col):
            chef.y = target_row
            chef.x = target_col

    def chef_movement(self, chef, up_key, down_key, left_key, right_key):
        if pyxel.btnp(up_key, MOVE_HOLD_FRAMES, MOVE_REPEAT_FRAMES):
            self.move_chef(chef, "up")
        elif pyxel.btnp(down_key, MOVE_HOLD_FRAMES, MOVE_REPEAT_FRAMES):
            self.move_chef(chef, "down")
        elif pyxel.btnp(left_key, MOVE_HOLD_FRAMES, MOVE_REPEAT_FRAMES):
            self.move_chef(chef, "left")
        elif pyxel.btnp(right_key, MOVE_HOLD_FRAMES, MOVE_REPEAT_FRAMES):
            self.move_chef(chef, "right")

    def update(self):
        #Chef 1
        self.chef_movement(self.chef1, pyxel.KEY_W, pyxel.KEY_S, pyxel.KEY_A, pyxel.KEY_D)
        #Chef 2
        self.chef_movement(self.chef2, pyxel.KEY_UP, pyxel.KEY_DOWN, pyxel.KEY_LEFT, pyxel.KEY_RIGHT)