from constants import DRAWER_NAMES
from drawer import Drawer
from chopping_board import ChoppingBoard
from equipment import Equipment
from dish_surface import DishSurface
from delivery_counter import DeliveryCounter
from dish_stack import DishStack
from bin import Bin

#Kitchen of the game, it groups the layout, the stations, the two chefs, and the available recipes
class Kitchen:
    def __init__(self, layout, chef1, chef2, recipes):
        self._layout = layout
        self._recipes = recipes
        self._chef1 = chef1
        self._chef2 = chef2
        #Grid with the same size as the layout, it holds a station object or None (floor and wall)
        self._stations = []
        self.build_stations()

    @property
    def layout(self):
        return self._layout

    @property
    def stations(self):
        return self._stations

    @property
    def recipes(self):
        return self._recipes

    @property
    def chef1(self):
        return self._chef1

    @property
    def chef2(self):
        return self._chef2

    #Reads the layout and creates one station object for each tile that needs it
    def build_stations(self):
        self._stations = []
        for row in range(len(self._layout)):
            station_row = []
            for column in range(len(self._layout[row])):
                name = self._layout[row][column]
                station_row.append(self.create_station(name, row, column))
            self._stations.append(station_row)

    #Returns the station that matches a tile name, or None if the tile has no station
    def create_station(self, name: str, row: int, column: int):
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

    #Returns the station at a tile, or None if it is floor, wall or outside the grid
    def get_station(self, row: int, column: int):
        if row < 0 or row >= len(self._stations):
            return None
        if column < 0 or column >= len(self._stations[row]):
            return None
        return self._stations[row][column]