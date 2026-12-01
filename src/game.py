import service_board
import kitchen

#Main class of the game, it groups the service board and the kitchen
class Game:
    def __init__(self, g_service_board: service_board.ServiceBoard, g_kitchen: kitchen.Kitchen):
        self._service_board = g_service_board
        self._kitchen = g_kitchen

    @property
    def service_board(self):
        return self._service_board

    @property
    def kitchen(self):
        return self._kitchen