import pyxel
from constants.constants import (TILE_SIZE, SERVICE_BOARD_HEIGHT, GRID_COLS, GRID_ROWS,
                                 CHEF_SPRITES, SPRITE_BANK, COLOR_TRANSPARENT)
from match.dish import Dish

#Chef entity with grid position, facing direction, and carried dish
class Chef:
    VALID_IDS = (1, 2)
    VALID_DIRECTIONS = ("up", "down", "left", "right")
    #Row and column offsets for each facing direction
    DIRECTION_OFFSETS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}

    def __init__(self, chef_id: int, x: int, y: int, facing: str = "down"):
        if type(chef_id) is not int:
            raise TypeError("Chef ID must be an integer.")
        if chef_id not in self.VALID_IDS:
            raise ValueError("Chef ID must be 1 or 2.")

        self.__chef_id = chef_id
        self.__x = None
        self.__y = None
        self.__facing = None
        self.__held_dish = None

        #Validate initial coordinates and direction through setters
        self.x = x
        self.y = y
        self.facing = facing

    @property
    def chef_id(self):
        return self.__chef_id

    @property
    def x(self):
        return self.__x

    @x.setter
    def x(self, value):
        if type(value) is not int:
            raise TypeError("X coordinate has to be an integer.")
        if value < 0 or value >= GRID_COLS:
            raise ValueError("X coordinate is out of kitchen bounds.")
        self.__x = value

    @property
    def y(self):
        return self.__y

    @y.setter
    def y(self, value):
        if type(value) is not int:
            raise TypeError("Y coordinate has to be an integer.")
        if value < 0 or value >= GRID_ROWS:
            raise ValueError("Y coordinate is out of kitchen bounds.")
        self.__y = value

    @property
    def facing(self):
        return self.__facing

    @facing.setter
    def facing(self, value: str):
        if type(value) is not str:
            raise TypeError("Direction has to be a string.")
        if value not in self.VALID_DIRECTIONS:
            raise ValueError("Invalid direction.")
        self.__facing = value

    @property
    def held_dish(self):
        return self.__held_dish

    @held_dish.setter
    def held_dish(self, value):
        if value is not None and not isinstance(value, Dish):
            raise TypeError("Held item must be a Dish or None.")
        self.__held_dish = value

    @property
    def is_carrying(self):
        return self.__held_dish is not None

    #Returns the (row, column) of the adjacent tile in the given direction
    def tile_in_direction(self, direction: str):
        row_offset, column_offset = self.DIRECTION_OFFSETS[direction]
        return self.__y + row_offset, self.__x + column_offset

    #Returns the (row, column) of the tile directly in front of the chef
    def facing_tile(self):
        return self.tile_in_direction(self.facing)

    #Draws the chef sprite and, if carrying one, the held dish on top
    def draw(self):
        px_x = self.x * TILE_SIZE
        px_y = SERVICE_BOARD_HEIGHT + self.y * TILE_SIZE
        u, v = CHEF_SPRITES[self.chef_id][self.facing]
        pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)

        if self.is_carrying:
            self.held_dish.draw(px_x, px_y)