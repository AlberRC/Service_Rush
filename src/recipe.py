#Recipe of a dish, with its ingredients, the equipment needed, the points it gives, the penalty, and the time limit
class Recipe:
    def __init__(self, name: str, ingredients: list, equipment: str,
                 points: int, penalty: int, time_limit: int):
        self._name = name
        self._ingredients = list(ingredients)
        self._equipment = equipment
        self._points = points
        self._penalty = penalty
        self._time_limit = time_limit

    @property
    def name(self):
        return self._name

    @property
    def ingredients(self):
        return list(self._ingredients)

    @property
    def equipment(self):
        return self._equipment

    @property
    def points(self):
        return self._points

    @property
    def penalty(self):
        return self._penalty

    @property
    def time_limit(self):
        return self._time_limit