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

    #Checks if some ingredients and a type of equipment make exactly this recipe:
    #same equipment, same ingredients (nothing missing or extra) and all of them ready
    def matches(self, ingredients, equipment_type: str) -> bool:
        if equipment_type != self.__equipment:
            return False
        names = sorted(ingredient.name for ingredient in ingredients)
        if names != sorted(self.__ingredients):
            return False
        for ingredient in ingredients:
            if not ingredient.is_ready:
                return False
        return True