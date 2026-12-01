from constants import MATCH_DURATION_FRAMES, FPS

#Board that keeps the state of the match, with orders waiting, score, failures, level, and remaining time
class ServiceBoard:
    def __init__(self, recipes):
        self._recipes = recipes
        self._orders = []
        self._score = 0
        self._failures = 0
        self._level = 1
        self._service_frames = MATCH_DURATION_FRAMES

    @property
    def recipes(self):
        return self._recipes

    @property
    def orders(self):
        return self._orders

    @property
    def score(self):
        return self._score

    @score.setter
    def score(self, value):
        self._score = value

    @property
    def failures(self):
        return self._failures

    @failures.setter
    def failures(self, value):
        self._failures = value

    @property
    def level(self):
        return self._level

    @level.setter
    def level(self, value):
        self._level = value

    @property
    def service_frames(self):
        return self._service_frames

    @service_frames.setter
    def service_frames(self, value):
        self._service_frames = value

#Seconds left until the service ends (the board counts frames, 30 frames = 1 second)
    @property
    def remaining_seconds(self):
        return max(0, self._service_frames) // FPS