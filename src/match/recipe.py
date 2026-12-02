#Recipe of a dish, with its ingredients, the equipment needed, the points it gives, the penalty, and the time limit
class Recipe:
    def __init__(self, name: str, ingredients: list, equipment: str,
                 points: int, penalty: int, time_limit: int):
        self.__name = name
        self.__ingredients = list(ingredients)
        self.__equipment = equipment
        self.__points = points
        self.__penalty = penalty
        self.__time_limit = time_limit

    @property
    def name(self):
        return self.__name

    @property
    def ingredients(self):
        return list(self.__ingredients)

    @property
    def equipment(self):
        return self.__equipment

    @property
    def points(self):
        return self.__points

    @property
    def penalty(self):
        return self.__penalty

    @property
    def time_limit(self):
        return self.__time_limit