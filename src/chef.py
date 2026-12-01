from dish import Dish

class Chef:

    VALID_DIRECTIONS = ("up", "down", "left", "right")

    def __init__(self, chef_id: int, x: int, y: int, facing: str = "down"):
        self._chef_id = chef_id
        self._x = x
        self._y = y
        self._held_dish = None
        self._facing = None
        self.facing = facing

    @property
    def chef_id(self):
        return self._chef_id

    @property
    def x(self):
        return self._x

    @x.setter
    def x(self, value):
        self._x = value

    @property
    def y(self):
        return self._y

    @y.setter
    def y(self, value):
        self._y = value

    @property
    def held_dish(self):
        return self._held_dish

    @held_dish.setter
    def held_dish(self, value):
        if value is not None and type(value) is not Dish:
            raise ValueError("It has to be a dish.")
        self._held_dish = value

    @property
    def is_carrying(self):
        return self._held_dish is not None

    @property
    def facing(self):
        return self._facing

    @facing.setter
    def facing(self, value: str):
        if value not in self.VALID_DIRECTIONS:
            raise ValueError("Invalid direction.")
        self._facing = value