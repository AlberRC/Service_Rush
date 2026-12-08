import pyxel
from constants.constants import (MATCH_DURATION_FRAMES, FPS, SCREEN_WIDTH, SERVICE_BOARD_HEIGHT,
                                 COLOR_BLACK, TICKET_WIDTH, COLOR_WHITE, MAX_FAILURES, SCORE_WIDTH)

#Board that keeps the state of the match, with orders waiting, score, failures, level, and remaining time
class ServiceBoard:
    def __init__(self, recipes):
        self.__recipes = recipes[:]
        self.__orders = []
        self.__score = 0
        self.__failures = 0
        self.__level = 1
        self.__service_frames = MATCH_DURATION_FRAMES

    @property
    def recipes(self):
        return self.__recipes[:]

    # Returns a copy of the orders list to avoid aliasing
    @property
    def orders(self):
        return self.__orders[:]

    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, value):
        self.__score = value
        if self.__score < 0:
            self.__score = 0

    @property
    def failures(self):
        return self.__failures

    @failures.setter
    def failures(self, value):
        if 0 <= value <= MAX_FAILURES:
            self.__failures = value
        else:
            raise ValueError(f"Failures should be between 0 and {MAX_FAILURES}.")

    @property
    def level(self):
        return self.__level

    @level.setter
    def level(self, value):
        if value >= 1:
            self.__level = value
        else:
            raise ValueError("The level has to be at least 1.")
    @property
    def service_frames(self):
        return self.__service_frames

    @service_frames.setter
    def service_frames(self, value):
        self.__service_frames = value
        if self.__service_frames < 0:
            self.__service_frames = 0

    #Seconds left until the service ends (the board counts frames, 30 frames = 1 second)
    @property
    def remaining_seconds(self):
        return max(0, self.__service_frames) // FPS

    def draw(self):
        pyxel.rect(0, 0, SCREEN_WIDTH, SERVICE_BOARD_HEIGHT, COLOR_BLACK)

        for i in range(len(self.__orders)):
            ticket_x = i * TICKET_WIDTH
            self.__orders[i].draw(ticket_x, 0)

        score_x = SCREEN_WIDTH - SCORE_WIDTH
        pyxel.text(score_x, 4, "PTS:" + str(self.score), COLOR_WHITE)
        pyxel.text(score_x, 13, "ERR:" + str(self.failures) + "/" + str(MAX_FAILURES), COLOR_WHITE)
        pyxel.text(score_x, 22, "TIME:" + str(self.remaining_seconds), COLOR_WHITE)