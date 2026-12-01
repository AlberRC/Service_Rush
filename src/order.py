from recipe import Recipe
from constants import FPS

#Order of a recipe, made by a customer, with the time left to deliver it
class Order:
    def __init__(self, recipe: Recipe):
        self._recipe = recipe
        self._total_frames = recipe.time_limit * FPS
        self._remaining_frames = self._total_frames

    @property
    def recipe(self):
        return self._recipe

    @property
    def total_frames(self):
        return self._total_frames

    @property
    def remaining_frames(self):
        return self._remaining_frames

    @remaining_frames.setter
    def remaining_frames(self, value: int):
        if type(value) != int:
            raise ValueError("Remaining frames has to be an integer.")
        self._remaining_frames = max(0, value)

    @property
    def remaining_seconds(self) -> int:
        return self._remaining_frames // FPS

    @property
    def is_expired(self) -> bool:
        return self._remaining_frames <= 0