from match.ingredient import Ingredient

#Recipe template with required ingredients, equipment, scoring, and time limit
class Recipe:
    VALID_EQUIPMENT = ("blender", "pan")

    def __init__(self, name: str, ingredients: list, equipment: str,
                 points: int, penalty: int, time_limit: int):
        if type(name) is not str:
            raise TypeError("Recipe name must be a string.")
        if len(name) == 0:
            raise ValueError("Recipe name cannot be empty.")

        if type(ingredients) is not list:
            raise TypeError("Ingredients must be a list.")
        if len(ingredients) == 0:
            raise ValueError("Ingredients list cannot be empty.")
        for ing_name in ingredients:
            if type(ing_name) is not str or ing_name not in Ingredient.VALID_NAMES:
                raise ValueError("Invalid ingredient name in recipe.")

        if type(equipment) is not str:
            raise TypeError("Equipment must be a string.")
        if equipment not in self.VALID_EQUIPMENT:
            raise ValueError("Invalid equipment type.")

        if type(points) is not int:
            raise TypeError("Points must be an integer.")
        if points <= 0:
            raise ValueError("Points must be greater than 0.")

        if type(penalty) is not int:
            raise TypeError("Penalty must be an integer.")
        if penalty < 0:
            raise ValueError("Penalty cannot be negative.")

        if type(time_limit) is not int:
            raise TypeError("Time limit must be an integer.")
        if time_limit <= 0:
            raise ValueError("Time limit must be greater than 0.")

        self.__name = name
        #Store a copy via slicing to prevent external aliasing
        self.__ingredients = ingredients[:]
        self.__equipment = equipment
        self.__points = points
        self.__penalty = penalty
        self.__time_limit = time_limit

    @property
    def name(self):
        return self.__name

    #Returns a copy of the required ingredient names to avoid aliasing
    @property
    def ingredients(self):
        return self.__ingredients[:]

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

    #True if the given equipment and ready ingredients match this exact recipe
    def matches(self, ingredients, equipment_type: str) -> bool:
        if equipment_type != self.__equipment:
            return False

        given_names = []
        for ingredient in ingredients:
            if not ingredient.is_ready:
                return False
            given_names.append(ingredient.name)

        return sorted(given_names) == sorted(self.__ingredients)