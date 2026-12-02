#Ingredient, with a name, a state, and whether it has been cooked or not
class Ingredient:
    #Name of the ingredients
    VALID_NAMES = ("tomato", "potato", "onion", "chorizo", "egg")
    #Name of the states of the ingredients
    VALID_STATES = ("raw", "chopped", "blended")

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