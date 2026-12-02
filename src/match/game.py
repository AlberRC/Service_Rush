import pyxel
from match.service_board import ServiceBoard
from match.kitchen import Kitchen

#Main class of the game, it groups the service board and the kitchen
class Game:
    def __init__(self, g_service_board: ServiceBoard, g_kitchen: Kitchen):
        self.__service_board = g_service_board
        self.__kitchen = g_kitchen

    @property
    def service_board(self):
        return self.__service_board

    @property
    def kitchen(self):
        return self.__kitchen

    def update(self):
        self.kitchen.update()

    def draw(self):
        pyxel.cls(0)
        self.service_board.draw()
        self.kitchen.draw()