import pyxel
from constants.constants import (TILE_SIZE, SERVICE_BOARD_HEIGHT, CHEF_SPRITES,
                                 SPRITE_BANK, COLOR_TRANSPARENT)
from match.dish import Dish

class Chef:
    VALID_DIRECTIONS = ("up", "down", "left", "right")
    #How the (row, column) changes when the chef looks or moves in each direction
    DIRECTION_OFFSETS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}

    def __init__(self, chef_id: int, x: int, y: int, facing: str = "down"):
        self.__chef_id = chef_id
        self.__x = x
        self.__y = y
        self.__held_dish = None
        self.__facing = None
        self.facing = facing

    @property
    def chef_id(self):
        return self.__chef_id

    @property
    def x(self):
        return self.__x

    @x.setter
    def x(self, value):
        self.__x = value

    @property
    def y(self):
        return self.__y

    @y.setter
    def y(self, value):
        self.__y = value

    @property
    def held_dish(self):
        return self.__held_dish

    @held_dish.setter
    def held_dish(self, value):
        if value is not None and type(value) is not Dish:
            raise ValueError("It has to be a dish.")
        self.__held_dish = value

    @property
    def is_carrying(self):
        return self.__held_dish is not None

    @property
    def facing(self):
        return self.__facing

    @facing.setter
    def facing(self, value: str):
        if value not in self.VALID_DIRECTIONS:
            raise ValueError("Invalid direction.")
        self.__facing = value

    #Returns the (row, column) of the tile next to the chef in a direction
    def tile_in_direction(self, direction: str):
        row_offset, column_offset = self.DIRECTION_OFFSETS[direction]
        return self.__y + row_offset, self.__x + column_offset

    #Returns the (row, column) of the tile the chef is facing
    def facing_tile(self):
        return self.tile_in_direction(self.facing)

    def draw(self):
        px_x = self.x * TILE_SIZE
        px_y = SERVICE_BOARD_HEIGHT + self.y * TILE_SIZE
        u, v = CHEF_SPRITES[self.chef_id][self.facing]
        pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)

        if self.is_carrying:
            self.held_dish.draw(px_x, px_y)