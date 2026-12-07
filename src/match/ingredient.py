#Ingredient, with a name, a state, and whether it has been cooked or not
class Ingredient:
    #Name of the ingredients
    VALID_NAMES = ("tomato", "potato", "onion", "chorizo", "egg")
    #Name of the states of the ingredients
    VALID_STATES = ("raw", "chopped", "blended")
    #Ingredients that have to be chopped before they can be used in a recipe (the egg goes whole)
    CHOPPABLE_NAMES = ("tomato", "potato", "onion", "chorizo")

    def __init__(self, name: str, state: str = "raw", cooked: bool = False):
        if name not in self.VALID_NAMES:
            raise ValueError("Invalid ingredient name")
        self.__name = name
        self.__state = None
        self.__cooked = None
        self.state = state
        self.cooked = cooked

    @property
    def name(self):
        return self.__name

    @property
    def state(self):
        return self.__state

    @state.setter
    def state(self, value: str):
        if type(value) != str or value not in self.VALID_STATES:
            raise ValueError("Invalid ingredient state.")
        self.__state = value

    @property
    def cooked(self):
        return self.__cooked

    @cooked.setter
    def cooked(self, value: bool):
        if type(value) != bool:
            raise ValueError("Cooked has to be a boolean.")
        self.__cooked = value

    #An ingredient can be chopped if it is one of the choppable ones
    @property
    def is_choppable(self):
        return self.__name in self.CHOPPABLE_NAMES

    #An ingredient is ready for a recipe if it is chopped, or if it does not need to be chopped
    @property
    def is_ready(self):
        return not self.is_choppable or self.__state == "chopped"

    #Chops the ingredient. Only a raw ingredient that can be chopped changes
    def chop(self):
        if self.is_choppable and self.__state == "raw":
            self.state = "chopped"