import pyxel
from constants.constants import (DRAWER_NAMES, SERVICE_BOARD_HEIGHT, GRID_ROWS,
                                 GRID_COLS, TILE_SIZE, TILE_SPRITES, SPRITE_BANK,
                                 COLOR_TRANSPARENT, WALKABLE_TILE, MOVE_HOLD_FRAMES,
                                 MOVE_REPEAT_FRAMES, CHEF1_UP, CHEF1_DOWN, CHEF1_RIGHT,
                                 CHEF1_LEFT, CHEF2_UP, CHEF2_DOWN, CHEF2_RIGHT, CHEF2_LEFT,
                                 CHEF1_ACTION, CHEF2_ACTION)
from match.chef import Chef
from match.recipe import Recipe
from match.service_board import ServiceBoard
from stations.drawer import Drawer
from stations.chopping_board import ChoppingBoard
from stations.equipment import Equipment
from stations.dish_surface import DishSurface
from stations.delivery_counter import DeliveryCounter
from stations.dish_stack import DishStack
from stations.bin import Bin

#Kitchen environment managing the tile map, stations, chefs, and player actions
class Kitchen:
    def __init__(self, layout, chef1: Chef, chef2: Chef, recipes, service_board: ServiceBoard):
        if type(layout) is not list or len(layout) != GRID_ROWS:
            raise ValueError(f"Layout must be a list of {GRID_ROWS} rows.")
        for row in layout:
            if type(row) is not list or len(row) != GRID_COLS:
                raise ValueError(f"Each layout row must have {GRID_COLS} columns.")

        if not isinstance(chef1, Chef) or chef1.chef_id != 1:
            raise TypeError("chef1 must be a Chef instance with ID 1.")
        if not isinstance(chef2, Chef) or chef2.chef_id != 2:
            raise TypeError("chef2 must be a Chef instance with ID 2.")

        if type(recipes) is not list or len(recipes) == 0:
            raise ValueError("Recipes must be a non-empty list.")
        for recipe in recipes:
            if not isinstance(recipe, Recipe):
                raise TypeError("All items in recipes must be Recipe instances.")

        if not isinstance(service_board, ServiceBoard):
            raise TypeError("service_board must be a ServiceBoard instance.")

        #Copy the layout to prevent external aliasing
        self.__layout = []
        for row in layout:
            self.__layout.append(row[:])

        self.__recipes = recipes[:]
        self.__chef1 = chef1
        self.__chef2 = chef2
        self.__service_board = service_board

        #2D grid matching layout dimensions
        self.__stations = []
        self.build_stations()

    #Returns a copy of the layout grid to avoid aliasing
    @property
    def layout(self):
        layout_copy = []
        for row in self.__layout:
            layout_copy.append(row[:])
        return layout_copy

    #Returns a copy of the 2D station grid
    @property
    def stations(self):
        stations_copy = []
        for row in self.__stations:
            stations_copy.append(row[:])
        return stations_copy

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

    @property
    def service_board(self):
        return self.__service_board

    #Populates the 2D station matrix according to the tile names in layout
    def build_stations(self):
        self.__stations = []
        for row in range(len(self.__layout)):
            station_row = []
            for column in range(len(self.__layout[row])):
                name = self.__layout[row][column]
                station_row.append(self.create_station(name, row, column))
            self.__stations.append(station_row)

    #Instantiates the appropriate Station subclass for a given tile identifier
    def create_station(self, name: str, row: int, column: int):
        if name in DRAWER_NAMES:
            return Drawer(row, column, name)
        if name == "board":
            return ChoppingBoard(row, column)
        if name == "blender" or name == "pan":
            return Equipment(row, column, name, self.recipes)
        if name == "worktop" or name == "pass":
            return DishSurface(row, column)
        if name == "serve":
            return DeliveryCounter(row, column, self.__service_board)
        if name == "plates":
            return DishStack(row, column)
        if name == "bin":
            return Bin(row, column)
        return None

    #Returns the station at (row, column), or None if floor, wall, or out of bounds
    def get_station(self, row: int, column: int):
        if row < 0 or row >= len(self.__stations):
            return None
        if column < 0 or column >= len(self.__stations[row]):
            return None
        return self.__stations[row][column]

    #True if (row, column) is within grid limits and corresponds to walkable floor
    def is_walkable(self, row: int, col: int):
        if row < 0 or row >= GRID_ROWS or col < 0 or col >= GRID_COLS:
            return False
        return self.__layout[row][col] == WALKABLE_TILE

    #Faces the chef in the given direction and moves forward if the target tile is walkable
    def move_chef(self, chef: Chef, direction: str):
        chef.facing = direction
        target_row, target_col = chef.tile_in_direction(direction)

        if self.is_walkable(target_row, target_col):
            chef.y = target_row
            chef.x = target_col

    #Handles directional keyboard input with controlled hold-and-repeat rate
    def chef_movement(self, chef: Chef, up_key, down_key, left_key, right_key):
        if pyxel.btnp(up_key, MOVE_HOLD_FRAMES, MOVE_REPEAT_FRAMES):
            self.move_chef(chef, "up")
        elif pyxel.btnp(down_key, MOVE_HOLD_FRAMES, MOVE_REPEAT_FRAMES):
            self.move_chef(chef, "down")
        elif pyxel.btnp(left_key, MOVE_HOLD_FRAMES, MOVE_REPEAT_FRAMES):
            self.move_chef(chef, "left")
        elif pyxel.btnp(right_key, MOVE_HOLD_FRAMES, MOVE_REPEAT_FRAMES):
            self.move_chef(chef, "right")

    #Returns the station directly in front of the chef, or None
    def facing_station(self, chef: Chef):
        row, column = chef.facing_tile()
        return self.get_station(row, column)

    #Triggers interaction with the facing station when the action key is pressed
    def chef_action(self, chef: Chef, action_key):
        if pyxel.btnp(action_key):
            station = self.facing_station(chef)
            if station is not None:
                station.interact(chef)

    #Processes movement and station interactions for both chefs each frame
    def update(self):
        self.chef_movement(self.chef1, CHEF1_UP, CHEF1_DOWN, CHEF1_LEFT, CHEF1_RIGHT)
        self.chef_action(self.chef1, CHEF1_ACTION)

        self.chef_movement(self.chef2, CHEF2_UP, CHEF2_DOWN, CHEF2_LEFT, CHEF2_RIGHT)
        self.chef_action(self.chef2, CHEF2_ACTION)

    #Renders the kitchen tiles, station contents, and both chefs
    def draw(self):
        for row in range(GRID_ROWS):
            for col in range(GRID_COLS):
                px_x = col * TILE_SIZE
                px_y = SERVICE_BOARD_HEIGHT + row * TILE_SIZE
                tile_name = self.__layout[row][col]

                u, v = TILE_SPRITES[tile_name]
                pyxel.blt(px_x, px_y, SPRITE_BANK, u, v, TILE_SIZE, TILE_SIZE, COLOR_TRANSPARENT)

                station = self.get_station(row, col)
                if station is not None:
                    station.draw(px_x, px_y)

        self.__chef1.draw()
        self.__chef2.draw()