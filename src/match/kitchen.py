import pyxel
from constants.constants import (DRAWER_NAMES, SERVICE_BOARD_HEIGHT, GRID_ROWS,
                                 GRID_COLS, TILE_SIZE, TILE_SPRITES, SPRITE_BANK,
                                 COLOR_TRANSPARENT, WALKABLE_TILE, MOVE_HOLD_FRAMES,
                                 MOVE_REPEAT_FRAMES, CHEF1_UP, CHEF1_DOWN, CHEF1_RIGHT,
                                 CHEF1_LEFT, CHEF2_UP, CHEF2_DOWN, CHEF2_RIGHT, CHEF2_LEFT,
                                 CHEF1_ACTION, CHEF2_ACTION)
from stations.drawer import Drawer
from stations.chopping_board import ChoppingBoard
from stations.equipment import Equipment
from stations.dish_surface import DishSurface
from stations.delivery_counter import DeliveryCounter
from stations.dish_stack import DishStack
from stations.bin import Bin


#Kitchen of the game, it groups the layout, the stations, the two chefs, and the available recipes
class Kitchen:
    def __init__(self, layout, chef1, chef2, recipes):
        self.__layout = layout
        self.__recipes = recipes[:]
        self.__chef1 = chef1
        self.__chef2 = chef2
        #Grid with the same size as the layout, it holds a station object or None (floor and wall)
        self.__stations = []
        self.build_stations()

    #Returns a deep copy of the layout grid to avoid aliasing
    @property
    def layout(self):
        layout_copy = []
        for row in self.__layout:
            layout_copy.append(row[:])
        return layout_copy

    @property
    def stations(self):
        return self.__stations

    #Returns a copy of the recipes list to avoid aliasing
    @property
    def recipes(self):
        return self.__recipes[:]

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
                station_row.append(self.create_station(name, row, column))
            self.__stations.append(station_row)

    #Returns the station that matches a tile name, or None if the tile has no station
    def create_station(self, name: str, row: int, column: int):
        if name in DRAWER_NAMES:
            return Drawer(row, column, name)
        if name == "board":
            return ChoppingBoard(row, column)
        if name == "blender" or name == "pan":
            return Equipment(row, column, name, self.__recipes)
        if name == "worktop" or name == "pass":
            return DishSurface(row, column)
        if name == "serve":
            return DeliveryCounter(row, column)
        if name == "plates":
            return DishStack(row, column)
        if name == "bin":
            return Bin(row, column)
        return None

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

                #Each station draws what it holds on top of its tile
                station = self.get_station(row, col)
                if station is not None:
                    station.draw(px_x, px_y)

        self.__chef1.draw()
        self.__chef2.draw()

    def is_walkable(self, row, col):
        if row < 0 or row >= GRID_ROWS or col < 0 or  col >= GRID_COLS:
            return False
        return self.__layout[row][col] == WALKABLE_TILE

    def move_chef(self, chef, direction):
        chef.facing = direction
        target_row, target_col = chef.tile_in_direction(direction)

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

    #Returns the station the chef is facing, or None if there is no station there
    def facing_station(self, chef):
        row, column = chef.facing_tile()
        return self.get_station(row, column)

    #When the action key is pressed, the station that the chef is facing reacts
    def chef_action(self, chef, action_key):
        if pyxel.btnp(action_key):
            station = self.facing_station(chef)
            if station is not None:
                station.interact(chef)

    def update(self):
        #Chef 1
        self.chef_movement(self.chef1, CHEF1_UP, CHEF1_DOWN, CHEF1_LEFT, CHEF1_RIGHT)
        self.chef_action(self.chef1, CHEF1_ACTION)
        #Chef 2
        self.chef_movement(self.chef2, CHEF2_UP, CHEF2_DOWN, CHEF2_LEFT, CHEF2_RIGHT)
        self.chef_action(self.chef2, CHEF2_ACTION)