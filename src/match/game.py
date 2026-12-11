import pyxel
from match.service_board import ServiceBoard
from match.kitchen import Kitchen
from constants.constants import (END_BOX_X, END_BOX_Y, END_BOX_WIDTH, END_BOX_HEIGHT,
                                 COLOR_BLACK, COLOR_WHITE, COLOR_RED)

#Main match controller that coordinates the service board and kitchen
class Game:
    def __init__(self, service_board: ServiceBoard, kitchen: Kitchen):
        if not isinstance(service_board, ServiceBoard):
            raise TypeError("service_board must be a ServiceBoard instance.")
        if not isinstance(kitchen, Kitchen):
            raise TypeError("kitchen must be a Kitchen instance.")

        self.__service_board = service_board
        self.__kitchen = kitchen

    @property
    def service_board(self):
        return self.__service_board

    @property
    def kitchen(self):
        return self.__kitchen

    #Advances match state and updates the kitchen while the match is active
    def update(self):
        self.service_board.update()
        if not self.service_board.is_finished:
            self.kitchen.update()

    #Renders the kitchen, the service board, and end-of-match banner when finished
    def draw(self):
        pyxel.cls(COLOR_BLACK)
        self.kitchen.draw()
        self.service_board.draw()
        if self.service_board.is_finished:
            self.draw_end_screen()

    #Draws the centered game-over box
    def draw_end_screen(self):
        pyxel.rect(END_BOX_X, END_BOX_Y, END_BOX_WIDTH, END_BOX_HEIGHT, COLOR_BLACK)
        pyxel.rectb(END_BOX_X, END_BOX_Y, END_BOX_WIDTH, END_BOX_HEIGHT, COLOR_WHITE)

        if self.service_board.is_game_over:
            pyxel.text(END_BOX_X + 38, END_BOX_Y + 10, "GAME OVER", COLOR_RED)
        else:
            pyxel.text(END_BOX_X + 42, END_BOX_Y + 10, "TIME UP", COLOR_WHITE)

        pyxel.text(END_BOX_X + 24, END_BOX_Y + 24,
                   "FINAL SCORE: " + str(self.service_board.score), COLOR_WHITE)